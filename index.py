import webview
import os

# ฟังก์ชันสร้าง UI ด้วย WebView
def create_webview():
    """
    สร้างและแสดงผลหน้า UI ด้วย PyWebView
    """
    # ตรวจสอบและอ่าน URL แรกจากไฟล์ filtered_urls.txt
    try:
        # ตรวจสอบว่าไฟล์มีอยู่จริงหรือไม่
        if os.path.exists("filtered_urls.txt"):
            with open("filtered_urls.txt", "r", encoding="utf-8") as file:
                urls = file.readlines()
                # เลือก URL ตัวแรกจากไฟล์และลบช่องว่าง (whitespace)
                post_url = urls[0].strip() if urls else ""
        else:
            post_url = ""  # กำหนดค่าว่างถ้าไม่พบไฟล์
            
    except Exception as e:
        print(f"เกิดข้อผิดพลาดในการอ่านไฟล์: {e}")
        post_url = ""  # กำหนดค่าว่างหากเกิดข้อผิดพลาด

    # HTML content ที่จะใช้แสดงใน WebView
    html_content = f"""
    <!DOCTYPE html>
    <html lang="th">

    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>เครื่องมือสำหรับโพสต์ Facebook</title>
        <link href="https://cdn.jsdelivr.net/npm/tailwindcss@2.1.2/dist/tailwind.min.css" rel="stylesheet">
        <style>
            .container {{
                max-width: 800px;
            }}
        </style>
    </head>
    <body class="bg-gray-100 font-sans p-6">
        <div class="container mx-auto bg-white p-8 rounded-lg shadow-xl mt-12">
            <h2 class="text-3xl font-bold text-gray-800 mb-6 text-center">เครื่องมือฝังโพสต์ Facebook</h2>
            
            <div class="mb-6">
                <label for="url" class="block text-gray-700 text-lg mb-2">URL ของโพสต์ที่คุณต้องการจะฝัง</label>
                <input type="text" id="url" class="w-full p-3 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500" placeholder="กรอก URL ของโพสต์ที่นี่" oninput="embedPost()">
            </div>
            
            <div class="mb-6">
                <label for="postUrl" class="block text-gray-700 text-lg mb-2">โพสต์ URL ที่ดึงมา</label>
                <input type="text" id="postUrl" class="w-full p-3 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500" value="{post_url}" readonly>
            </div>
            
            <div class="flex justify-center mb-6">
                <button id="copyBtn" class="px-6 py-3 bg-green-600 text-white rounded-full hover:bg-green-700 transition duration-300 ease-in-out">คัดลอก URL</button>
            </div>
            
            <div class="mb-6 border p-4 rounded-md bg-gray-50 text-center min-h-64 flex items-center justify-center">
                <div id="postPreview" class="text-gray-600 text-sm">กรุณากรอก URL ของโพสต์ Facebook ที่ถูกต้องเพื่อดูตัวอย่าง</div>
            </div>
            
            <!-- Submit Button -->
            <div class="flex justify-center">
                <button id="submitBtn" class="px-6 py-3 bg-blue-600 text-white rounded-full hover:bg-blue-700 transition duration-300 ease-in-out">Submit</button>
            </div>
        </div>
        
        <script>
            // ฟังก์ชันสำหรับฝังโพสต์ตาม URL
            function embedPost() {{
                const url = document.getElementById('url').value.trim();
                const postPreview = document.getElementById('postPreview');
                const postUrlInput = document.getElementById('postUrl');
                
                // ตรวจสอบว่า URL เป็นโพสต์ Facebook ที่ถูกต้องหรือไม่
                if (url.includes('facebook.com') && url.includes('posts')) {{
                    postPreview.innerHTML = ` 
                        <iframe src="https://www.facebook.com/plugins/post.php?href=${{encodeURIComponent(url)}}&width=500&show_text=true&height=500" width="100%" height="auto" style="border:none;overflow:hidden" scrolling="no" frameborder="0" allowfullscreen="true" allow="autoplay; clipboard-write; encrypted-media; picture-in-picture; web-share"></iframe>
                    `;
                    postUrlInput.value = url;
                }} else {{
                    postPreview.innerHTML = 'กรุณากรอก URL ของโพสต์ Facebook ที่ถูกต้อง';
                    postUrlInput.value = '';
                }}
            }}
            
            // คัดลอก URL ไปยัง Clipboard เมื่อกดปุ่ม "คัดลอก URL"
            document.getElementById('copyBtn').addEventListener('click', function() {{
                const postUrlInput = document.getElementById('postUrl');
                if (postUrlInput.value) {{
                    postUrlInput.select();
                    document.execCommand('copy');
                    alert('คัดลอก URL เรียบร้อยแล้ว!');
                }} else {{
                    alert('ไม่มี URL ที่จะคัดลอก!');
                }}
            }});
            
            // เรียกฟังก์ชัน embedPost() เพื่อแสดงผลเมื่อโหลดหน้าจอเสร็จ
            window.onload = function() {{
                embedPost();
            }};
            
            // ฟังก์ชันการส่งข้อมูลไปยัง main.py
            document.getElementById('submitBtn').addEventListener('click', function() {{
                const url = document.getElementById('url').value;
                // ส่งข้อมูลไปยัง main.py โดยใช้ fetch
                if (url === "") {{
                    alert("กรุณากรอก URL ของโพสต์");
                    return;
                }}
                fetch('/submit', {{
                    method: 'POST',
                    headers: {{
                        'Content-Type': 'application/json',
                    }},
                    body: JSON.stringify({{
                        url: url
                    }})
                }})
                .then(response => response.json())
                .then(data => {{
                    alert('ข้อมูลถูกส่งไปยัง main.py: ' + data.message);
                }})
                .catch(error => {{
                    console.error('Error:', error);
                    alert('เกิดข้อผิดพลาดในการส่งข้อมูล');
                }});
            }});
        </script>
    </body>
    </html>
    """

    # สร้างและแสดงหน้าต่าง WebView
    webview.create_window('Facebook Post Embedder', html=html_content)
    webview.start()

if __name__ == '__main__':
    create_webview()
