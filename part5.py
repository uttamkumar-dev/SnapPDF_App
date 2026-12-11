js3 = """
function makeOfflinePDF(imgs, st) {
  let pdf = "%PDF-1.3\\n", objs = [], offsets =;
  function addObj(s) { offsets.push(pdf.length); objs.push(s); pdf += objs.length + " 0 obj\\n" + s + "\\nendobj\\n"; }
  addObj("<< /Type /Catalog /Pages 2 0 R >>");
  let kids = imgs.map((_, i) => (3 + i * 3) + " 0 R").join(" ");
  addObj("<< /Type /Pages /Kids [" + kids + "] /Count " + imgs.length + " >>");
  let binChunks = [new TextEncoder().encode(pdf)];
  let curLen = pdf.length;
  imgs.forEach((dataUrl, i) => {
    let raw = atob(dataUrl.split(',')[1]);
    let bytes = new Uint8Array(raw.length);
    for (let j = 0; j < raw.length; j++) bytes[j] = raw.charCodeAt(j);
    let pId = 3 + i * 3, cId = pId + 1, imId = pId + 2;
    let pStr = pId + " 0 obj\\n<< /Type /Page /Parent 2 0 R /MediaBox [0 0 595 842] /Contents " + cId + " 0 R /Resources << /XObject << /Im0 " + imId + " 0 R >> >> >>\\nendobj\\n";
    offsets.push(curLen); binChunks.push(new TextEncoder().encode(pStr)); curLen += pStr.length;
    let cmd = "q 555 0 0 780 20 30 cm /Im0 Do Q";
    let cStr = cId + " 0 obj\\n<< /Length " + cmd.length + " >>\\nstream\\n" + cmd + "\\nendstream\\nendobj\\n";
    offsets.push(curLen); binChunks.push(new TextEncoder().encode(cStr)); curLen += cStr.length;
    let imHead = imId + " 0 obj\\n<< /Type /XObject /Subtype /Image /Width 800 /Height 1100 /ColorSpace /DeviceRGB /BitsPerComponent 8 /Filter /DCTDecode /Length " + bytes.length + " >>\\nstream\\n";
    let imFoot = "\\nendstream\\nendobj\\n";
    offsets.push(curLen); binChunks.push(new TextEncoder().encode(imHead), bytes, new TextEncoder().encode(imFoot));
    curLen += imHead.length + bytes.length + imFoot.length;
  });
  let xrefPos = curLen;
  let xref = "xref\\n0 " + offsets.length + "\\n0000000000 65535 f \\n";
  for (let k = 1; k < offsets.length; k++) xref += String(offsets[k]).padStart(10, '0') + " 00000 n \\n";
  let trailer = xref + "trailer\\n<< /Size " + offsets.length + " /Root 1 0 R >>\\nstartxref\\n" + xrefPos + "\\n%%EOF";
  binChunks.push(new TextEncoder().encode(trailer));
  let blob = new Blob(binChunks, { type: "application/pdf" });
  let a = document.createElement('a');
  a.href = URL.createObjectURL(blob); a.download = "SnapPDF_Offline.pdf"; a.click();
  st.innerText = "✅ Offline PDF taiyar aur download ho gaya!";
}
</script></body></html>
"""
with open("www/index.html", "a") as f:
    f.write(js3)
print("ALL PARTS COMPLETE!")
