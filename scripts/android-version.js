'use strict';
// Single release version for the Revision 19 / Google Play project.
const fs = require('node:fs');
const assert = require('node:assert/strict');
const version = Object.freeze(require('../android-version.json'));
assert.ok(Number.isInteger(version.versionCode) && version.versionCode > 0 && version.versionCode <= 2100000000, 'Invalid versionCode');
assert.match(version.versionName, /^\d+\.\d+\.\d+$/, 'Invalid versionName');

function readVersion(build) {
  const codes = [...build.matchAll(/^\s*versionCode\s+(\d+)\s*$/gm)];
  const names = [...build.matchAll(/^\s*versionName\s+['"]([^'"]+)['"]\s*$/gm)];
  assert.equal(codes.length, 1, 'Expected exactly one versionCode');
  assert.equal(names.length, 1, 'Expected exactly one versionName');
  return {versionCode: Number(codes[0][1]), versionName: names[0][1]};
}
function verify(build) {
  assert.deepEqual(readVersion(build), version, 'Gradle version differs from android-version.json');
}
function apply(build) {
  // The unmodified Revision 19 ZIP is intentionally kept as a migration base.
  assert.deepEqual(readVersion(build), {versionCode: 22, versionName: '1.0.2'}, 'Unexpected Revision 19 base version');
  const next = build.replace(/^([ \t]*versionCode[ \t]+)\d+([ \t]*\r?)$/m, (_, prefix, suffix) => prefix + version.versionCode + suffix)
    .replace(/^([ \t]*versionName[ \t]+)['"][^'"]+['"]([ \t]*\r?)$/m, (_, prefix, suffix) => prefix + "'" + version.versionName + "'" + suffix);
  verify(next);
  return next;
}
module.exports = {version, readVersion, verify, apply};
if (require.main === module) {
  const gradle = process.argv[2];
  assert.ok(gradle, 'Usage: node scripts/android-version.js <app/build.gradle>');
  verify(fs.readFileSync(gradle, 'utf8'));
  process.stdout.write('version_code=' + version.versionCode + '\nversion_name=' + version.versionName + '\n');
}
