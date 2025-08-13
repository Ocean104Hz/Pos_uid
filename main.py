from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from webdriver_manager.chrome import ChromeDriverManager  # ใช้ติดตั้ง driver อัตโนมัติ
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# ใช้ webdriver-manager เพื่อจัดการ chromedriver
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

# เปิดเว็บ
driver.get('https://developers.facebook.com/docs/plugins/embedded-posts/')

# สร้างไฟล์เพื่อบันทึกข้อมูล
file_path = "output_urls.txt"

# รอให้ element ที่มี id 'param_href' โหลดเสร็จ
try:
    # รอให้ input ที่มี id="param_href" โหลด
    input_field = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "param_href"))
    )

    # กรอกข้อมูล URL ลงใน input ที่มี id="param_href"
    input_field.clear()  # เคลียร์ค่าที่มีอยู่ก่อน
    input_field.send_keys('https://web.facebook.com/sorrayuth9115/posts/pfbid022PzSeTT6UviyA7nYCAiNcgdTmRRfHFCEYzmMfTmmHF1pQSbVkKx9Ud8EoBBz95xMl')

    # รอให้ปุ่ม 'Get Code' โหลด
    button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//a[@role='button' and contains(text(), 'Get Code')]"))
    )

    # คลิกที่ปุ่ม 'Get Code'
    print("คลิกปุ่ม 'Get Code' ครั้งแรก")
    button.click()

    # รอให้หน้าโหลดหรือปุ่มที่สองปรากฏ
    time.sleep(2)

    # ดึงทุก <span> ที่มี class="atv"
    atv_spans = WebDriverWait(driver, 10).until(
        EC.presence_of_all_elements_located((By.CSS_SELECTOR, "span.atv"))
    )

    # เปิดไฟล์เพื่อเขียนข้อมูล
    with open(file_path, "w", encoding="utf-8") as file:
        # ลูปผ่านทุก span ที่พบและเขียนข้อมูลลงในไฟล์
        for atv_span in atv_spans:
            file.write(f"{atv_span.text}\n")  # เขียน URL ในแต่ละบรรทัด

    print(f"ข้อมูลถูกบันทึกในไฟล์ {file_path}")

except Exception as e:
    print(f"เกิดข้อผิดพลาด: {e}")

finally:
    # ปิดเบราว์เซอร์
    driver.quit()
