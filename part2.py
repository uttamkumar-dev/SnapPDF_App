ui = """
<div class="card">
<h2>📸 SnapPDF & KB Lite</h2>
<p style="font-size:13px;color:#555">100% Offline Photo Compressor & PDF Maker</p>
<input type="file" id="imgInput" accept="image/*" multiple>
<select id="mode">
<option value="kb">Photo Ko Chhota Karein (Target KB)</option>
<option value="pdf">Photos Ko PDF Banayein (1 File)</option>
</select>
<input type="number" id="targetKB" value="50" placeholder="Kitne KB chahiye? (Jaise 20, 50, 100)">
<button onclick="processFiles()">⚡ Abhi Convert Karein</button>
<div id="status"></div>
</div>
<canvas id="canvas" style="display:none"></canvas>
"""
with open("www/index.html", "a") as f:
    f.write(ui)
print("Part 2 Ready!")
