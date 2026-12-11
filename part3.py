js1 = """
<script>
async function compressImage(file, maxKB) {
  return new Promise((resolve) => {
    const img = new Image();
    img.src = URL.createObjectURL(file);
    img.onload = () => {
      const canvas = document.getElementById('canvas');
      let w = img.width, h = img.height;
      if (w > 1200) { h = Math.round(h * (1200 / w)); w = 1200; }
      canvas.width = w; canvas.height = h;
      const ctx = canvas.getContext('2d');
      ctx.drawImage(img, 0, 0, w, h);
      let q = 0.9, dataUrl = canvas.toDataURL('image/jpeg', q);
      while ((dataUrl.length * 0.75) / 1024 > maxKB && q > 0.1) {
        q -= 0.08;
        dataUrl = canvas.toDataURL('image/jpeg', q);
      }
      resolve(dataUrl);
    };
  });
}
"""
with open("www/index.html", "a") as f:
    f.write(js1)
print("Part 3 Ready!")
