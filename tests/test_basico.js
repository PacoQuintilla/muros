// Prueba mínima: lectura de números con coma y punto. Ejecutar: node tests/test_basico.js
const assert = require("assert");
function num(txt) { if (txt == null || String(txt).trim() === "") return null; const v = Number(String(txt).trim().replace(",", ".")); return Number.isFinite(v) ? v : null; }
assert.strictEqual(num("2,5"), 2.5); assert.strictEqual(num("2.5"), 2.5); assert.strictEqual(num(""), null);
console.log("fallos: 0");
