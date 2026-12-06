const fs = require('fs');
const src = fs.readFileSync('package/setup.js', 'utf8');
const b64 = src.match(/const BLOB\s*=\s*'([^']+)'/)[1];
const key = 'plain-crypto-js';
const data = Buffer.from(b64, 'base64');
const out = Buffer.from(data.map((x, i) => x ^ key.charCodeAt(i % key.length)));
console.log(out.toString());