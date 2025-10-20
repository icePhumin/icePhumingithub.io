<!doctype html>
<html lang="th">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <title>ฟอร์มกรอกประวัติส่วนตัว</title>
  <style>
    :root{--max-width:760px;--accent:#2563eb}
    body{font-family:system-ui,-apple-system,Segoe UI,Roboto,'Noto Sans Thai',"Helvetica Neue",Arial;padding:20px;background:#f3f4f6;color:#111}
    .container{max-width:var(--max-width);margin:0 auto;background:#fff;padding:20px;border-radius:12px;box-shadow:0 6px 18px rgba(0,0,0,.06)}
    h1{font-size:1.25rem;margin-bottom:6px}
    p.lead{color:#4b5563;margin-top:0;margin-bottom:18px}
    form{display:grid;grid-template-columns:1fr 1fr;gap:12px}
    label{font-size:.9rem;margin-bottom:6px;display:block}
    input[type=text], input[type=email], input[type=tel], input[type=date], textarea, select{width:100%;padding:8px;border:1px solid #d1d5db;border-radius:8px;font-size:.95rem}
    textarea{min-height:90px;resize:vertical}
    .full{grid-column:1/3}
    .actions{display:flex;gap:10px;align-items:center;margin-top:10px}
    button{background:var(--accent);color:#fff;border:none;padding:10px 14px;border-radius:8px;cursor:pointer}
    button.secondary{background:#6b7280}
    .preview{margin-top:18px;padding:12px;border-radius:8px;background:#f8fafc;border:1px solid #e6eef9}
    .row{display:flex;gap:10px}
    small.hint{color:#6b7280}
    @media (max-width:720px){form{grid-template-columns:1fr}
      .full{grid-column:auto}}
  </style>
</head>
<body>
  <div class="container">
    <h1>ฟอร์มกรอกประวัติส่วนตัว (ฉบับย่อ)</h1>
    <p class="lead">กรอกข้อมูลพื้นฐานด้านล่างแล้วกด "แสดงตัวอย่าง" เพื่อดูผลลัพธ์</p>

    <form id="bioForm">
      <div>
        <label for="fullname">ชื่อ-นามสกุล</label>
        <input id="fullname" name="fullname" type="text" placeholder="เช่น สมชาย ใจดี" required>
      </div>

      <div>
        <label for="birthdate">วัน/เดือน/ปีเกิด</label>
        <input id="birthdate" name="birthdate" type="date">
      </div>

      <div>
        <label for="email">อีเมล</label>
        <input id="email" name="email" type="email" placeholder="you@example.com">
      </div>

      <div>
        <label for="phone">เบอร์โทรศัพท์</label>
        <input id="phone" name="phone" type="tel" placeholder="09x-xxx-xxxx">
      </div>

      <div class="full">
        <label for="address">ที่อยู่ (สั้น ๆ)</label>
        <textarea id="address" name="address" placeholder="บ้านเลขที่ ตำบล อำเภอ จังหวัด"></textarea>
      </div>

      <div>
        <label for="education">วุฒิการศึกษา</label>
        <select id="education" name="education">
          <option value="">-- เลือก --</option>
          <option>มัธยมต้น</option>
          <option>มัธยมปลาย / ปวช.</option>
          <option>ปริญญาตรี</option>
          <option>ปริญญาโท</option>
          <option>ปริญญาเอก</option>
          <option>อื่น ๆ</option>
        </select>
      </div>

      <div>
        <label for="position">ตำแหน่งที่สนใจ / ปัจจุบัน</label>
        <input id="position" name="position" type="text" placeholder="เช่น ผู้ดูแลระบบ, นักพัฒนาเว็บ">
      </div>

      <div class="full">
        <label for="skills">ทักษะ / ความสามารถ (คั่นด้วยลูกน้ำ)</label>
        <input id="skills" name="skills" type="text" placeholder="เช่น HTML, CSS, JavaScript, Linux">
        <small class="hint">ตัวอย่าง: HTML, CSS, JavaScript</small>
      </div>

      <div>
        <label for="profilePic">อัปโหลดรูป (ไม่บังคับ)</label>
        <input id="profilePic" name="profilePic" type="file" accept="image/*">
      </div>

      <div>
        <label for="note">หมายเหตุสั้น ๆ</label>
        <input id="note" name="note" type="text" placeholder="คำแนะนำเพิ่มเติม (ถ้ามี)">
      </div>

      <div class="full actions">
        <button type="button" id="previewBtn">แสดงตัวอย่าง</button>
        <button type="button" id="downloadBtn" class="secondary">ดาวน์โหลดเป็น JSON</button>
        <small style="margin-left:auto;color:#6b7280">ฟอร์มนี้เป็นแบบ client-side เท่านั้น</small>
      </div>
    </form>

    <div id="preview" class="preview" hidden>
      <h3>ตัวอย่างข้อมูล</h3>
      <pre id="previewText" style="white-space:pre-wrap;margin:6px 0"></pre>
      <div id="picPreview"></div>
    </div>
  </div>

  <script>
    const form = document.getElementById('bioForm');
    const previewBtn = document.getElementById('previewBtn');
    const preview = document.getElementById('preview');
    const previewText = document.getElementById('previewText');
    const downloadBtn = document.getElementById('downloadBtn');
    const picInput = document.getElementById('profilePic');
    const picPreview = document.getElementById('picPreview');

    function gatherData(){
      const data = {
        fullname: document.getElementById('fullname').value.trim(),
        birthdate: document.getElementById('birthdate').value,
        email: document.getElementById('email').value.trim(),
        phone: document.getElementById('phone').value.trim(),
        address: document.getElementById('address').value.trim(),
        education: document.getElementById('education').value,
        position: document.getElementById('position').value.trim(),
        skills: document.getElementById('skills').value.split(',').map(s=>s.trim()).filter(Boolean),
        note: document.getElementById('note').value.trim()
      };
      return data;
    }

    previewBtn.addEventListener('click', ()=>{
      if(!document.getElementById('fullname').value.trim()){
        alert('กรุณากรอกชื่อ-นามสกุล');
        document.getElementById('fullname').focus();
        return;
      }
      const data = gatherData();
      previewText.textContent = JSON.stringify(data, null, 2);
      preview.hidden = false;

      // รูปภาพ preview
      picPreview.innerHTML = '';
      const file = picInput.files[0];
      if(file){
        const img = document.createElement('img');
        img.style.maxWidth = '140px';
        img.style.borderRadius = '8px';
        img.style.marginTop = '8px';
        img.alt = 'profile';
        const reader = new FileReader();
        reader.onload = e => img.src = e.target.result;
        reader.readAsDataURL(file);
        picPreview.appendChild(img);
      }

      // scroll to preview on small screens
      preview.scrollIntoView({behavior:'smooth'});
    });

    downloadBtn.addEventListener('click', ()=>{
      const data = gatherData();
      const blob = new Blob([JSON.stringify(data, null, 2)], {type:'application/json'});
      const url = URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = (document.getElementById('fullname').value.trim() || 'profile') + '.json';
      document.body.appendChild(a);
      a.click();
      a.remove();
      URL.revokeObjectURL(url);
    });

    // ป้องกัน form ส่งแบบปกติ
    form.addEventListener('submit', e=>e.preventDefault());
  </script>
</body>
</html>
