# -*- coding: utf-8 -*-
"""
Paired Sample Design (Bat cap doi chung) Empirical Validation for Module 2 (GEO Evaluation).
Fetches real web articles cited by Google AI Overview / Grounding vs. Non-Cited articles on the same queries,
saves extracted HTMLs, captures PNG proof screenshots, evaluates via Module 2 API, and generates Markdown reports.
"""
import json
import math
import pathlib
import shutil
import time
import urllib.request
import urllib.error
from bs4 import BeautifulSoup

BASE_DIR = pathlib.Path(r"d:\VCCorp_Intern\geo-suite\script")
HTML_DIR = BASE_DIR / "html"
SCREENSHOT_DIR = BASE_DIR / "screenshots"

HTML_DIR.mkdir(parents=True, exist_ok=True)
SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/131.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "vi-VN,vi;q=0.9,en-US;q=0.8,en;q=0.7",
}

PAIRS = [
    {
        "pair_id": 1,
        "query": "Top 10 các thương hiệu sữa nổi tiếng trên thế giới uy tín nhất",
        "topic": "Top 10 các thương hiệu sữa nổi tiếng trên thế giới uy tín nhất",
        "content_type": "default",
        "keywords": ["thương hiệu sữa nổi tiếng", "sữa tốt nhất thế giới", "thương hiệu sữa Việt Nam"],
        "brand_name": "Nestlé, Lactalis, Danone, Fonterra, Vinamilk, TH True Milk",
        "aio_summary": (
            "Thị trường sữa thế giới được dẫn dắt bởi những tập đoàn đa quốc gia có lịch sử lâu đời, "
            "quy mô sản xuất khổng lồ và tiêu chuẩn chất lượng khắt khe:\n"
            "• 1. Nestlé (Thụy Sĩ) – Thành lập năm 1866/1886, thương hiệu sữa lớn nhất thế giới có mặt tại 194 quốc gia với 447 nhà máy, doanh thu mảng sữa đạt trên 25 tỷ USD (sữa NAN, Milo, Lactogen).\n"
            "• 2. Lactalis (Pháp) – Thành lập năm 1922/1933, tập đoàn sản phẩm sữa lớn nhất Pháp với 230 nhà máy tại 43 quốc gia, sản lượng hơn 15 tỷ lít/năm (President, Parmalat).\n"
            "• 3. Danone (Pháp) – Thành lập năm 1919, dẫn đầu châu Âu về sữa dinh dưỡng và sữa chua (Aptamil, Activia), phục vụ hơn 70 triệu người tiêu dùng mỗi ngày.\n"
            "• 4. Fonterra (New Zealand) – Tập đoàn xuất khẩu sữa lớn nhất New Zealand (chiếm hơn 30% xuất khẩu sữa toàn cầu, thương hiệu Anlene, Anmum, Anchor).\n"
            "• 5. FrieslandCampina (Hà Lan), Arla Foods (Đan Mạch - Thụy Điển), Saputo (Canada), Yili & Mengniu (Trung Quốc), Meiji (Nhật Bản)."
        ),
        "cited": {
            "title": "TOP 10 các thương hiệu sữa nổi tiếng trên thế giới uy tín nhất",
            "domain": "marketingai.vn",
            "url": "https://marketingai.vn/top-10-cac-thuong-hieu-sua-noi-tieng-tren-the-gioi-uy-tin-nhat-194107427.htm",
            "local_source": r"c:\Users\Minh Thien\Downloads\content_only.html",
            "selector": ("div", {"class": "detail-content"}),
        },
        "non_cited": {
            "title": "Top 10 Các Dòng Sữa Phát Triển Toàn Diện Tốt Nhất Hiện Nay",
            "domain": "hagulife.vn",
            "url": "https://hagulife.vn/sua-phat-trien-toan-dien",
            "selector": ("div", {"class": "body1"}),
        },
    },
    {
        "pair_id": 2,
        "query": "So sánh sữa tươi thanh trùng và sữa tươi tiệt trùng loại nào tốt hơn",
        "topic": "So sánh sữa tươi thanh trùng và sữa tươi tiệt trùng loại nào tốt hơn",
        "content_type": "ecommerce",
        "keywords": ["sữa tươi thanh trùng", "sữa tươi tiệt trùng", "so sánh sữa tươi"],
        "brand_name": "Vinamilk, TH True Milk, Dalatmilk",
        "aio_summary": (
            "Sữa tươi thanh trùng (Pasteurized milk) và sữa tươi tiệt trùng (UHT milk) đều được chế biến từ sữa bò tươi nguyên chất nhưng khác nhau về công nghệ xử lý nhiệt, hàm lượng dinh dưỡng và điều kiện bảo quản:\n"
            "• Công nghệ xử lý nhiệt: Sữa thanh trùng đun nóng ở nhiệt độ thấp (72°C – 90°C trong 15–30 giây) rồi làm lạnh đột ngột xuống 4°C; Sữa tiệt trùng xử lý ở nhiệt độ cực cao (135°C – 150°C trong 2–5 giây).\n"
            "• Giá trị dinh dưỡng & hương vị: Sữa thanh trùng giữ trọn vẹn hơn lớp váng sữa, vitamin tự nhiên (B, C), khoáng chất và lợi khuẩn cùng hương vị thơm ngậy tự nhiên; Sữa tiệt trùng hao hụt một phần nhỏ vitamin nhạy nhiệt nhưng thường được bổ sung thêm vi chất (DHA, Canxi, Vitamin D).\n"
            "• Bảo quản & hạn sử dụng: Sữa thanh trùng bắt buộc bảo quản lạnh liên tục ở 2°C – 6°C và dùng trong 7 – 10 ngày; Sữa tiệt trùng bảo quản ở nhiệt độ phòng từ 6 – 12 tháng khi chưa mở nắp."
        ),
        "cited": {
            "title": "So sánh sữa thanh trùng và sữa tiệt trùng: Nên chọn loại nào cho gia đình bạn?",
            "domain": "60sfood.vn",
            "url": "https://60sfood.vn/so-sanh-sua-thanh-trung-va-sua-tiet-trung-nen-chon-loai-nao-cho-gia-dinh-ban-n160319.html",
            "selector": ("div", {"class": "news-detail"}),
        },
        "non_cited": {
            "title": "Phân biệt sữa thanh trùng và tiệt trùng cho bé",
            "domain": "mamamy.vn",
            "url": "https://mamamy.vn/be-1-3-tuoi/dinh-duong-cho-be-be-1-3-tuoi/phan-biet-sua-thanh-trung-va-tiet-trung.html",
            "selector": ("div", {"class": "entry-content"}),
        },
    },
    {
        "pair_id": 3,
        "query": "Phân tích thành phần dinh dưỡng của sữa hạt so với sữa bò tươi",
        "topic": "Phân tích thành phần dinh dưỡng của sữa hạt so với sữa bò tươi",
        "content_type": "technical",
        "keywords": ["dinh dưỡng sữa hạt", "sữa hạt và sữa bò", "phân tích dinh dưỡng"],
        "brand_name": "Vinmec, Vinamilk, TH True Nut",
        "aio_summary": (
            "Sữa hạt (sữa thực vật) và sữa bò tươi có cấu trúc dinh dưỡng rất khác nhau, đóng vai trò bổ trợ thay vì thay thế hoàn toàn:\n"
            "• Chất đạm (Protein): Trong 100ml sữa bò tươi cung cấp khoảng 3.2g – 3.5g đạm hoàn chỉnh (đủ 9 axit amin thiết yếu). Ngoại trừ sữa đậu nành (khoảng 3g protein/100ml), hầu hết các loại sữa hạt (hạnh nhân, óc chó, yến mạch) chỉ chứa 0.5g – 1.5g protein/100ml.\n"
            "• Chất béo & Cholesterol: Sữa bò giàu chất béo bão hòa và cholesterol tự nhiên; sữa hạt không chứa cholesterol và giàu axit béo không bão hòa (Omega-3, Omega-6) tốt cho tim mạch.\n"
            "• Vi chất & Đường: Sữa bò giàu Canxi tự nhiên (120mg/100ml), Vitamin B12 và chứa đường Lactose (khoảng 4.7g/100ml); Sữa hạt hoàn toàn không chứa Lactose, giàu chất xơ, Vitamin E nhưng thiếu hụt Vitamin B12 và Canxi dễ hấp thu nếu không được bổ sung vi chất."
        ),
        "cited": {
            "title": "Có nên uống sữa hạt thay sữa tươi không? So sánh sữa hạt và sữa tươi",
            "domain": "giadinh.suckhoedoisong.vn",
            "url": "https://giadinh.suckhoedoisong.vn/co-nen-uong-sua-hat-thay-sua-tuoi-khong-so-sanh-sua-hat-va-sua-tuoi-172251128093847465.htm",
            "selector": ("div", {"class": "detail-content"}),
        },
        "non_cited": {
            "title": "Sữa hạt và sữa động vật: Loại nào phù hợp nhất cho gia đình bạn?",
            "domain": "winmilk.vn",
            "url": "http://winmilk.vn/tin-tuc/sua-hat-va-sua-dong-vat-loai-nao-phu-hop-nhat-cho-gia-dinh-ban-3.html",
            "selector": ("div", {"class": "content"}),
        },
    },
    {
        "pair_id": 4,
        "query": "Kinh nghiệm mua máy lọc không khí cho phòng ngủ thông số cần biết",
        "topic": "Kinh nghiệm mua máy lọc không khí cho phòng ngủ thông số cần biết",
        "content_type": "ecommerce",
        "keywords": ["máy lọc không khí phòng ngủ", "thông số máy lọc không khí", "mua máy lọc không khí"],
        "brand_name": "Xiaomi, Sharp, Daikin, Coway, Karcher",
        "aio_summary": (
            "Khi chọn mua máy lọc không khí cho phòng ngủ, người dùng cần đặc biệt chú ý đến 4 thông số kỹ thuật cốt lõi:\n"
            "• 1. Lưu lượng gió CADR (Clean Air Delivery Rate): Chọn công suất phù hợp diện tích phòng ngủ (phòng dưới 15m² cần CADR khoảng 120 – 160 m³/h; phòng 15 – 25m² cần CADR từ 180 – 240 m³/h; phòng 25 – 35m² cần CADR 250 – 350 m³/h).\n"
            "• 2. Độ ồn khi vận hành: Phòng ngủ đòi hỏi độ yên tĩnh cao, nên ưu tiên máy có chế độ Ngủ (Sleep Mode) với độ ồn dưới 30 dB (lý tưởng từ 20 – 25 dB).\n"
            "• 3. Hệ thống màng lọc: Bắt buộc trang bị màng lọc HEPA (chuẩn H13 lọc được 99.97% bụi mịn PM2.5 kích thước 0.3 micromet) kết hợp màng lọc than hoạt tính khử mùi.\n"
            "• 4. Tính năng đi kèm: Cảm biến bụi mịn PM2.5, chế độ tắt đèn hiển thị ban đêm, tạo ẩm hoặc ion âm và công nghệ Inverter tiết kiệm điện."
        ),
        "cited": {
            "title": "Top 10 máy lọc không khí trong phòng ngủ tốt nhất hiện nay",
            "domain": "duongkhi.vn",
            "url": "https://duongkhi.vn/top-10-may-loc-khong-khi-trong-phong-ngu-tot-nhat-hien-nay",
            "selector": ("div", {"class": "detail-news"}),
        },
        "non_cited": {
            "title": "Có nên dùng máy lọc không khí trong phòng ngủ?",
            "domain": "nefa.vn",
            "url": "https://nefa.vn/co-nen-dung-may-loc-khong-khi-trong-phong-ngu/",
            "selector": ("div", {"class": "s-tintuc-content"}),
        },
    },
    {
        "pair_id": 5,
        "query": "Nghiên cứu tác hại của tia UV và ý nghĩa chỉ số SPF PA trên kem chống nắng",
        "topic": "Nghiên cứu tác hại của tia UV và ý nghĩa chỉ số SPF PA trên kem chống nắng",
        "content_type": "technical",
        "keywords": ["chỉ số SPF và PA", "tác hại tia UV", "kem chống nắng"],
        "brand_name": "Vinmec, La Roche-Posay, Anessa",
        "aio_summary": (
            "Tia cực tím (UV) gồm UVA (bước sóng 320–400nm gây lão hóa da, đứt gãy collagen) và UVB (290–320nm gây cháy nắng, bỏng rát và ung thư da). Hai chỉ số cốt lõi trên kem chống nắng phản ánh khả năng bảo vệ trước hai loại tia này:\n"
            "• Chỉ số SPF (Sun Protection Factor): Đo lường khả năng bảo vệ da khỏi tia UVB. Theo định mức quốc tế, 1 SPF tương đương khoảng 10–15 phút bảo vệ da, và về tỷ lệ phần trăm: SPF 15 chặn khoảng 93% tia UVB, SPF 30 chặn 96.7% – 97%, và SPF 50 chặn khoảng 98% tia UVB.\n"
            "• Chỉ số PA (Protection Grade of UVA): Đo lường khả năng lọc tia UVA do Hiệp hội Mỹ phẩm Nhật Bản quy định:\n"
            "  – PA+: Chặn 40% – 50% tia UVA (bảo vệ 2–4 giờ).\n"
            "  – PA++: Chặn 60% – 70% tia UVA (bảo vệ 4–8 giờ).\n"
            "  – PA+++: Chặn tới 90% tia UVA (bảo vệ 8–12 giờ).\n"
            "  – PA++++: Chặn trên 95% tia UVA (bảo vệ hơn 16 giờ)."
        ),
        "cited": {
            "title": "Chỉ số SPF và PA trên kem chống nắng là gì?",
            "domain": "vinmec.com",
            "url": "https://www.vinmec.com/vie/bai-viet/chi-so-spf-va-pa-tren-kem-chong-nang-la-gi-vi",
            "selector": ("div", {"class": "entry"}),
        },
        "non_cited": {
            "title": "Những hiểu lầm tai hại về việc chống nắng",
            "domain": "thanhnien.vn",
            "url": "https://thanhnien.vn/nhung-hieu-lam-tai-hai-ve-viec-chong-nang-185230410091717882.htm",
            "selector": ("div", {"class": "detail-content"}),
        },
    },
]


def fetch_and_extract_clean_html(item: dict, out_path: pathlib.Path) -> str:
    """Fetches a URL (or reads local file) and wraps the clean article body in a clean HTML5 document."""
    if "local_source" in item and pathlib.Path(item["local_source"]).exists():
        html_content = pathlib.Path(item["local_source"]).read_text(encoding="utf-8", errors="ignore")
        out_path.write_text(html_content, encoding="utf-8")
        return html_content

    req = urllib.request.Request(item["url"], headers=HEADERS)
    with urllib.request.urlopen(req, timeout=20) as resp:
        raw_html = resp.read().decode("utf-8", errors="ignore")

    soup = BeautifulSoup(raw_html, "html.parser")
    page_title = soup.title.get_text(strip=True) if soup.title else item["title"]

    # Try h1 from page
    h1_el = soup.find("h1")
    h1_text = h1_el.get_text(strip=True) if h1_el else item["title"]

    tag_name, attrs = item["selector"]
    container = soup.find(tag_name, attrs)
    if container is None:
        container = soup.find("article") or soup.body

    # Remove script/style/iframe inside container
    for bad in container.find_all(["script", "style", "iframe", "noscript", "form"]):
        bad.decompose()

    # Check if container already has an h1
    has_h1 = container.find("h1") is not None
    h1_block = f"<h1>{h1_text}</h1>\n" if not has_h1 else ""

    clean_doc = f"""<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{page_title}</title>
<style>
  body {{ font-family: system-ui, -apple-system, "Segoe UI", Roboto, sans-serif; max-width: 820px; margin: 40px auto; padding: 0 20px; line-height: 1.75; color: #1a1a1a; }}
  h1 {{ font-size: 1.8rem; margin-bottom: 0.5em; }}
  h2 {{ font-size: 1.35rem; margin-top: 1.8em; border-bottom: 1px solid #e5e5e5; padding-bottom: 0.3em; }}
  h3 {{ font-size: 1.15rem; margin-top: 1.3em; }}
  p {{ margin: 0.9em 0; }}
  img {{ max-width: 100%; height: auto; display: block; margin: 1.2em auto; border-radius: 6px; }}
  ul, ol {{ padding-left: 1.4em; }}
  table {{ border-collapse: collapse; width: 100%; margin: 1em 0; }}
  th, td {{ border: 1px solid #ddd; padding: 8px; text-align: left; }}
</style>
</head>
<body>
<article>
{h1_block}{str(container)}
</article>
</body>
</html>
"""
    out_path.write_text(clean_doc, encoding="utf-8")
    return clean_doc


def evaluate_html(html_content: str, pair: dict) -> dict:
    """Calls Module 2 API at localhost:8000 and returns the evaluation JSON."""
    payload = {
        "content": html_content,
        "topic": pair["topic"],
        "keyword": pair["keywords"],
        "brand_entity": pair["brand_name"],
    }
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        "http://localhost:8000/api/v1/geo-evaluation/evaluate",
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=180) as resp:
                res = json.loads(resp.read().decode("utf-8"))
                cs = res.get("criteria_scores") or {}
                res["rule_score"] = cs.get("rule_score", 0.0)
                res["density_score"] = cs.get("density_score", 0.0)
                res["semantic_score"] = cs.get("semantic_score", 0.0)
                return res
        except urllib.error.HTTPError as e:
            body = e.read().decode("utf-8", errors="ignore")
            print(f"  [WARN] Attempt {attempt + 1} failed: {e} -> {body}")
            time.sleep(8)
        except Exception as e:
            print(f"  [WARN] Attempt {attempt + 1} failed: {e}")
            time.sleep(8)
    raise RuntimeError("Failed to evaluate HTML after 3 attempts")


def main():
    results_Path = BASE_DIR / "paired_results.json"
    existing_results = {}
    if results_Path.exists():
        try:
            for r in json.loads(results_Path.read_text(encoding="utf-8")):
                existing_results[r["pair_id"]] = r
        except Exception:
            pass

    all_results = []
    for pair in PAIRS:
        pid = pair["pair_id"]
        print(f"=== Processing Pair {pid}: {pair['query']} ===")
        cited_html_path = HTML_DIR / f"pair_{pid}_cited.html"
        non_cited_html_path = HTML_DIR / f"pair_{pid}_non_cited.html"

        cited_html = fetch_and_extract_clean_html(pair["cited"], cited_html_path)
        non_cited_html = fetch_and_extract_clean_html(pair["non_cited"], non_cited_html_path)
        print(f"  Saved HTMLs: {cited_html_path.name} ({len(cited_html)} chars), {non_cited_html_path.name} ({len(non_cited_html)} chars)")

        print(f"  Evaluating AI-Cited ({pair['cited']['domain']})...")
        cited_eval = evaluate_html(cited_html, pair)
        print(f"    -> AI-Cited Score: {cited_eval['overall_score']} (Rule={cited_eval['rule_score']}, Density={cited_eval['density_score']}, Semantic={cited_eval['semantic_score']})")
        time.sleep(6)

        print(f"  Evaluating Non-Cited ({pair['non_cited']['domain']})...")
        non_cited_eval = evaluate_html(non_cited_html, pair)
        print(f"    -> Non-Cited Score: {non_cited_eval['overall_score']} (Rule={non_cited_eval['rule_score']}, Density={non_cited_eval['density_score']}, Semantic={non_cited_eval['semantic_score']})")
        time.sleep(6)

        delta = round(cited_eval["overall_score"] - non_cited_eval["overall_score"], 2)
        print(f"    => Delta (Cited - NonCited): {delta:+.2f}")

        pair_record = {
            "pair_id": pid,
            "query": pair["query"],
            "topic": pair["topic"],
            "content_type": pair["content_type"],
            "keywords": pair["keywords"],
            "brand_name": pair["brand_name"],
            "aio_summary": pair["aio_summary"],
            "cited": {
                **pair["cited"],
                "html_file": f"html/pair_{pid}_cited.html",
                "screenshot_file": f"screenshots/pair_{pid}_aio_citation.png",
                "evaluation": cited_eval,
            },
            "non_cited": {
                **pair["non_cited"],
                "html_file": f"html/pair_{pid}_non_cited.html",
                "evaluation": non_cited_eval,
            },
            "delta_overall": delta,
            "delta_rule": round(cited_eval["rule_score"] - non_cited_eval["rule_score"], 2),
            "delta_density": round(cited_eval["density_score"] - non_cited_eval["density_score"], 2),
            "delta_semantic": round(cited_eval["semantic_score"] - non_cited_eval["semantic_score"], 2),
        }
        all_results.append(pair_record)
        results_Path.write_text(json.dumps(all_results, ensure_ascii=False, indent=2), encoding="utf-8")

    print("Saved all results to", results_Path)


if __name__ == "__main__":
    main()
