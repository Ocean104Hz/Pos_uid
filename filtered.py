import re

# กำหนดเส้นทางไฟล์ที่มีข้อมูล
input_file = "output_urls.txt"
output_file = "filtered_urls.txt"

# กำหนด Regular Expression เพื่อจับ URL ที่ต้องการ (เฉพาะที่มี "sorrayuth9115")
url_pattern = re.compile(r'https://www\.facebook\.com/sorrayuth9115/posts/\d+')

# เปิดไฟล์ที่มีข้อมูล
with open(input_file, "r", encoding="utf-8") as infile:
    # อ่านข้อมูลจากไฟล์
    lines = infile.readlines()

# เปิดไฟล์ใหม่เพื่อบันทึกข้อมูลที่กรองออกมา
with open(output_file, "w", encoding="utf-8") as outfile:
    # ลูปผ่านทุกบรรทัดในไฟล์
    for line in lines:
        # ใช้ Regular Expression เพื่อหาข้อมูลที่ตรงกับ URL รูปแบบที่ต้องการ
        match = url_pattern.search(line)
        if match:
            # เขียน URL ที่ตรงกับ pattern ลงในไฟล์ใหม่
            outfile.write(match.group() + "\n")

print(f"ข้อมูลที่กรองแล้วถูกบันทึกในไฟล์ {output_file}")
