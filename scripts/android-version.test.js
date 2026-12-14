'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const {version, apply, verify, readVersion} = require('./android-version.js');
const base = "android {\n    defaultConfig {\n        applicationId 'com.erjuandy.goles1000.global'\n        versionCode 22\n        versionName '1.0.2'\n    }\n}\n";
test('applies the canonical release version and preserves applicationId', () => {
  const result = apply(base);
  assert.deepEqual(readVersion(result), version);
  assert.match(result, /applicationId 'com\.erjuandy\.goles1000\.global'/);
  verify(result);
});
test('rejects stale and duplicate version values', () => {
  assert.throws(() => verify(base));
  assert.throws(() => apply(base + '\nversionCode 23\n'));
  assert.throws(() => apply(base.replace('versionCode 22', 'versionCode 23')));
});
