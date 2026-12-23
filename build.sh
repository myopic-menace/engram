#!/usr/bin/env bash
# Engram build: Gradle-free. Tests must pass before the APK is packaged.
set -euo pipefail
VERSION="${VERSION:-2.19.1}"
CODE="${CODE:-28}"
TC=${TC:-/root/tc}
AJ=$TC/aj/android-36/android.jar
AJRES=$TC/aj/android-34/android.jar  # this aapt2 cannot read the API 35+ resource table
AAPT2=$TC/aapt2dl/aapt2/bin/Linux/aapt2
DX=$TC/bt/common/framework/dx.jar
ZIPALIGN=$TC/bt/linux-x86/bin/zipalign
KS=${ENGRAM_KEYS:-/root/engram-keys}/engram.p12
PW=$(cat ${ENGRAM_KEYS:-/root/engram-keys}/pass.txt)
cd "$(dirname "$0")"
B=build; rm -rf $B; mkdir -p $B/gen/com/ev/engram $B/classes $B/res $B/test-classes dist assets/builtin

echo "▸ BuildConfig $VERSION ($CODE)"
cat > $B/gen/com/ev/engram/BuildConfig.java <<EOF
package com.ev.engram;
public final class BuildConfig { public static final String VERSION = "$VERSION"; public static final int CODE = $CODE; }
EOF
sed -i "s/E.version = '[^']*'/E.version = '$VERSION'/" assets/web/js/app.js

# Maths/chemistry rendering is vendored in assets/sdk/katex; an APK without it shows raw $…$ in every course.
for f in katex.min.js katex.min.css mhchem.min.js fonts/KaTeX_Main-Regular.woff2; do
  test -s "assets/sdk/katex/$f" || { echo "✗ assets/sdk/katex/$f is missing" >&2; exit 1; }
done

echo "▸ Built-in courses"
rm -f assets/builtin/*.zip
for c in course-src/*/; do
  name=$(basename "$c")
  node assets/web/js/validate.js "$c"
  (cd "$c" && find . -type f ! -name '.DS_Store' | sort | TZ=UTC zip -X -q -D "../../assets/builtin/$name.zip" -@)
done

echo "▸ JS tests"
node test/logic.test.js

echo "▸ Resources"
$AAPT2 compile --dir res -o $B/res/compiled.zip
$AAPT2 link -I $AJRES --manifest AndroidManifest.xml -A assets $B/res/compiled.zip \
  --min-sdk-version 30 --target-sdk-version 36 --version-code $CODE --version-name $VERSION \
  --java $B/gen --auto-add-overlay -o $B/base.apk

echo "▸ Java"
javac -nowarn -source 8 -target 8 -bootclasspath $AJ -d $B/classes $(find src $B/gen -name '*.java') 2>&1 | grep -vE 'JAVA_TOOL|bootstrap|source value 8|target value 8|To suppress|^warning|^[0-9]+ warning' || true
test -f $B/classes/com/ev/engram/MainActivity.class

echo "▸ JVM tests"
javac -nowarn -d $B/test-classes -cp $TC/json-classes src/com/ev/engram/CourseStore.java test/jvm/CourseStoreTest.java 2>&1 | grep -v JAVA_TOOL || true
java -cp $TC/json-classes:$B/test-classes CourseStoreTest 2>&1 | grep -v JAVA_TOOL
javac -nowarn -d $B/test-classes -cp $TC/json-classes src/com/ev/engram/ReminderTime.java test/jvm/ReminderTest.java 2>&1 | grep -v JAVA_TOOL || true
java -cp $TC/json-classes:$B/test-classes com.ev.engram.ReminderTest 2>&1 | grep -v JAVA_TOOL

echo "▸ Dex + package"
java -jar $DX --dex --min-sdk-version=26 --output=$B/classes.dex $B/classes 2>&1 | grep -v JAVA_TOOL || true
cp $B/base.apk $B/unaligned.apk
(cd $B && zip -q -j unaligned.apk classes.dex)
LD_LIBRARY_PATH=$TC/bt/linux-x86/lib64 $ZIPALIGN -p -f 4 $B/unaligned.apk $B/aligned.apk
java -cp $TC/apksig-classes:$TC/sign Sign $KS "$PW" engram $B/aligned.apk dist/Engram-$VERSION.apk 2>&1 | grep -v JAVA_TOOL
# Signing key guard: the APK must be signed by the key pinned in signing-cert.sha256, or it
# will not install as an update. Never make a new key to get past this; restore the existing one.
python3 -I tools/apk-cert.py "dist/Engram-$VERSION.apk" --expect "$(tr -d ' \n' < signing-cert.sha256)" >/dev/null || { rm -f "dist/Engram-$VERSION.apk"; echo "✗ Wrong signing key: restore the original key, do not create a new one." >&2; exit 1; }
echo "▸ Signer matches signing-cert.sha256"
ls -la dist/Engram-$VERSION.apk
