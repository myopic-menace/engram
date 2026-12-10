#!/usr/bin/env bash
# Re-creates /root/tc (dx, zipalign, android.jar 34+36, apksig + Sign, aapt2, org.json for tests)
set -e
mkdir -p /root/tc && cd /root/tc
[ -d bt ] || { git clone -q --depth 1 --filter=blob:none --sparse https://github.com/GrapheneOS/platform_prebuilts_build-tools bt; (cd bt && git sparse-checkout set --no-cone '/common/framework/dx.jar' '/linux-x86/bin/zipalign' '/linux-x86/lib64/libc++.so'); }
chmod +x bt/linux-x86/bin/zipalign
[ -d aj ] || { git clone -q --depth 1 --filter=blob:none --no-checkout https://github.com/Reginer/aosp-android-jar aj; (cd aj && git sparse-checkout init --no-cone && git sparse-checkout set --no-cone '/android-36/android.jar' '/android-34/android.jar' && git checkout -q); }
[ -d apksig ] || git clone -q --depth 1 https://github.com/GrapheneOS/platform_tools_apksig apksig
if [ ! -d apksig-classes ]; then find apksig/src/main/java -name '*.java' | grep -vE 'kms/(gcp|aws)/' > /tmp/apksrc.txt; mkdir -p apksig-classes; javac -nowarn -d apksig-classes @/tmp/apksrc.txt 2>/dev/null; fi
mkdir -p sign; cp /home/claude/engram/tools/Sign.java sign/; (cd sign && javac -nowarn -cp ../apksig-classes -d . Sign.java 2>/dev/null)
[ -f aapt2dl/aapt2/bin/Linux/aapt2 ] || { pip download -q aapt2 --no-deps -d aapt2dl; (cd aapt2dl && unzip -o -q *.whl); }
chmod +x aapt2dl/aapt2/bin/Linux/aapt2
[ -d json-classes ] || { git clone -q --depth 1 https://github.com/stleary/JSON-java jsonjava; mkdir -p json-classes; javac -nowarn -d json-classes $(find jsonjava/src/main/java -name '*.java') 2>/dev/null; }
echo toolchain ready
# reference FSRS implementation, used only by test/logic.test.js to cross-check the scheduler
mkdir -p /root/tc/npm && cd /root/tc/npm && [ -d tsfsrs ] || { npm pack ts-fsrs >/dev/null 2>&1 && mkdir -p tsfsrs && tar xzf ts-fsrs-*.tgz -C tsfsrs; }
