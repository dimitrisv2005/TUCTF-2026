# supply drop

**Category:** web (supply chain)
**Flag:** `TUCTF{a_s1ngl3_p0st1nst4ll_0wns_th3_wh0l3_tr33}`

The challenge hosts a private npm registry at `supply-drop.tuctf.com` serving a package `plain-crypto-js@4.2.1`. The name is a nudge: a single malicious `postinstall` script owns everything that installs the package.

## Pull the package

```powershell
npm pack plain-crypto-js@4.2.1 --registry https://supply-drop.tuctf.com
tar xzf plain-crypto-js-4.2.1.tgz
```

Three files: `index.js`, `package.json`, `setup.js` ([`package/`](package/)). `package.json` has:

```json
"scripts": { "postinstall": "node setup.js" }
```

## The payload

`setup.js` contains a big base64 `BLOB` that it decodes at install time. Rather than run the untrusted `postinstall`, I decoded the blob offline. It's base64 → XOR with the key `plain-crypto-js` ([`decode.js`](decode.js)):

```js
const src = fs.readFileSync('package/setup.js', 'utf8');
const b64 = src.match(/const BLOB\s*=\s*'([^']+)'/)[1];
const key = 'plain-crypto-js';
const data = Buffer.from(b64, 'base64');
const out = Buffer.from(data.map((x, i) => x ^ key.charCodeAt(i % key.length)));
console.log(out.toString());
```

```
node decode.js
```

→ ([`flag.png`](flag.png))

```flag
TUCTF{a_s1ngl3_p0st1nst4ll_0wns_th3_wh0l3_tr33}
```

## Lesson

`postinstall` runs arbitrary code on every `npm install`. Audit lifecycle scripts (or install with `--ignore-scripts`) before trusting a package — a single hooked script compromises the whole dependency tree.
