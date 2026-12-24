# Reading words off a picture

Tesseract 5 (Apache License 2.0, see LICENSE.txt), used by "Label a picture". It runs on the phone; nothing is sent anywhere.

- `core.js`, `core.wasm`: tesseract.js-core 6.1.2, the SIMD LSTM build, unchanged
- `eng.bin`: `eng.traineddata.gz` from @tesseract.js-data/eng 1.0.0, `4.0.0_best_int`, unchanged. The name has no `.gz` because Android's packer unpacks files that end that way.
