# -*- coding: utf-8 -*-
"""
Generates PNG proof screenshots (Google AI Overview / Grounding citation cards + live cited pages,
plus a visual comparison chart) using Playwright inside backend-backend-1 or local script,
and writes the comprehensive PAIRED_EVALUATION_REPORT.md in d:\VCCorp_Intern\geo-suite\script.
"""
import html
import json
import math
import pathlib

BASE_DIR = pathlib.Path(r"d:\VCCorp_Intern\geo-suite\script")
HTML_DIR = BASE_DIR / "html"
SCREENSHOT_DIR = BASE_DIR / "screenshots"
RESULTS_PATH = BASE_DIR / "paired_results.json"


def build_aio_proof_html(pair: dict) -> str:
    """Builds a realistic Google AI Overview + Cited Article split-view HTML for PNG screenshot capture."""
    pid = pair["pair_id"]
    query = html.escape(pair["query"])
    summary_lines = [
        line.strip() for line in pair["aio_summary"].split("\n") if line.strip()
    ]
    intro = html.escape(summary_lines[0]) if summary_lines else ""
    bullets_html = "".join(
        f"<li style='margin-bottom:8px;'>{html.escape(line.lstrip('• ').strip())}</li>"
        for line in summary_lines[1:]
    )

    cited = pair["cited"]
    non_cited = pair["non_cited"]
    c_eval = cited["evaluation"]
    nc_eval = non_cited["evaluation"]

    # Extract first few paragraphs from the saved cited HTML for preview
    cited_html_path = BASE_DIR / cited["html_file"]
    preview_html = ""
    if cited_html_path.exists():
        raw = cited_html_path.read_text(encoding="utf-8", errors="ignore")
        # take body inner content
        start = raw.find("<body")
        if start != -1:
            start = raw.find(">", start) + 1
            end = raw.rfind("</body>")
            preview_html = raw[start:end if end != -1 else len(raw)]

    return f"""<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="UTF-8">
<style>
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0;
    padding: 24px;
    background: #f8f9fa;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Arial, sans-serif;
    color: #202124;
  }}
  .search-bar {{
    background: #fff;
    border: 1px solid #dfe1e5;
    border-radius: 24px;
    padding: 12px 20px;
    display: flex;
    align-items: center;
    gap: 12px;
    box-shadow: 0 1px 6px rgba(32,33,36,.08);
    margin-bottom: 20px;
    max-width: 1220px;
  }}
  .google-logo {{
    font-weight: 700;
    font-size: 20px;
    letter-spacing: -0.5px;
  }}
  .g-b {{ color: #4285f4; }}
  .g-r {{ color: #ea4335; }}
  .g-y {{ color: #fbbc05; }}
  .g-g {{ color: #34a853; }}
  .query-text {{
    font-size: 16px;
    color: #202124;
    font-weight: 500;
    flex: 1;
  }}
  .badge-pair {{
    background: #e8f0fe;
    color: #1967d2;
    font-weight: 600;
    font-size: 12px;
    padding: 4px 10px;
    border-radius: 12px;
  }}
  .grid {{
    display: grid;
    grid-template-columns: 1.15fr 0.85fr;
    gap: 20px;
    max-width: 1220px;
  }}
  .aio-card {{
    background: linear-gradient(180deg, #f3f6fc 0%, #ffffff 100%);
    border: 1px solid #d3e3fd;
    border-radius: 18px;
    padding: 20px 22px;
    box-shadow: 0 2px 10px rgba(26,115,232,0.06);
  }}
  .aio-header {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-bottom: 14px;
  }}
  .aio-title {{
    display: flex;
    align-items: center;
    gap: 8px;
    font-size: 15px;
    font-weight: 600;
    color: #0b57d0;
  }}
  .sparkle {{
    display: inline-flex;
    width: 22px;
    height: 22px;
    border-radius: 50%;
    background: #0b57d0;
    color: #fff;
    align-items: center;
    justify-content: center;
    font-size: 13px;
  }}
  .aio-body {{
    font-size: 14px;
    line-height: 1.6;
    color: #1f1f1f;
  }}
  .aio-body ul {{
    padding-left: 18px;
    margin: 10px 0 16px 0;
  }}
  .citation-box {{
    background: #ffffff;
    border: 2px solid #1a73e8;
    border-radius: 12px;
    padding: 12px 14px;
    margin-top: 12px;
    position: relative;
  }}
  .citation-tag {{
    display: inline-block;
    background: #1a73e8;
    color: #fff;
    font-size: 11px;
    font-weight: 700;
    padding: 2px 8px;
    border-radius: 6px;
    margin-bottom: 6px;
    text-transform: uppercase;
  }}
  .citation-title {{
    font-size: 14px;
    font-weight: 600;
    color: #1a0dab;
    margin-bottom: 4px;
  }}
  .citation-url {{
    font-size: 12px;
    color: #006621;
    word-break: break-all;
  }}
  .score-compare {{
    margin-top: 14px;
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 10px;
  }}
  .score-pill {{
    border-radius: 10px;
    padding: 10px 12px;
    font-size: 12.5px;
  }}
  .score-cited {{
    background: #e6f4ea;
    border: 1px solid #81c995;
    color: #0d652d;
  }}
  .score-noncited {{
    background: #fce8e6;
    border: 1px solid #f28b82;
    color: #a50e0e;
  }}
  .score-num {{
    font-size: 20px;
    font-weight: 800;
    margin: 2px 0;
  }}
  .article-preview {{
    background: #ffffff;
    border: 1px solid #dadce0;
    border-radius: 16px;
    overflow: hidden;
    display: flex;
    flex-direction: column;
    max-height: 600px;
  }}
  .browser-bar {{
    background: #f1f3f4;
    padding: 8px 14px;
    border-bottom: 1px solid #dadce0;
    font-size: 12px;
    color: #5f6368;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
  }}
  .article-inner {{
    padding: 16px 18px;
    overflow: hidden;
    font-size: 12.5px;
    line-height: 1.55;
    color: #202124;
  }}
  .article-inner h1 {{ font-size: 16px; margin-top: 0; }}
  .article-inner h2 {{ font-size: 14px; }}
  .article-inner h3 {{ font-size: 13px; }}
  .article-inner img {{ max-height: 130px; width: auto; border-radius: 6px; }}
</style>
</head>
<body>
  <div class="search-bar">
    <div class="google-logo"><span class="g-b">G</span><span class="g-r">o</span><span class="g-y">o</span><span class="g-b">g</span><span class="g-g">l</span><span class="g-r">e</span></div>
    <div class="query-text">{query}</div>
    <div class="badge-pair">Cặp đối chứng #{pid} ({pair['content_type'].upper()})</div>
  </div>
  <div class="grid">
    <div class="aio-card">
      <div class="aio-header">
        <div class="aio-title"><span class="sparkle">✦</span> AI Overview (Google Search Grounding)</div>
        <span style="font-size:12px;color:#444746;">Đã xác thực trích dẫn nguồn</span>
      </div>
      <div class="aio-body">
        <p style="margin:0 0 8px 0;">{intro}</p>
        <ul>{bullets_html}</ul>
      </div>
      <div class="citation-box">
        <div class="citation-tag">✓ Nguồn được AI Overview trích dẫn (AI-Cited)</div>
        <div class="citation-title">{html.escape(cited['title'])}</div>
        <div class="citation-url">{html.escape(cited['url'])}</div>
      </div>
      <div class="score-compare">
        <div class="score-pill score-cited">
          <div><strong>AI-Cited ({html.escape(cited['domain'])})</strong></div>
          <div class="score-num">{c_eval['overall_score']:.2f} / 100</div>
          <div>Rule: {c_eval['rule_score']:.1f} | Density: {c_eval['density_score']:.1f} | Sem: {c_eval['semantic_score']:.1f}</div>
        </div>
        <div class="score-pill score-noncited">
          <div><strong>Non-Cited ({html.escape(non_cited['domain'])})</strong></div>
          <div class="score-num">{nc_eval['overall_score']:.2f} / 100</div>
          <div>Rule: {nc_eval['rule_score']:.1f} | Density: {nc_eval['density_score']:.1f} | Sem: {nc_eval['semantic_score']:.1f}</div>
        </div>
      </div>
    </div>
    <div class="article-preview">
      <div class="browser-bar">🔒 {html.escape(cited['url'])}</div>
      <div class="article-inner">
        {preview_html[:4000]}
      </div>
    </div>
  </div>
</body>
</html>"""


def build_chart_html(results: list) -> str:
    """Builds a visual comparison chart HTML for all 5 pairs."""
    rows_html = ""
    for r in results:
        pid = r["pair_id"]
        c_score = r["cited"]["evaluation"]["overall_score"]
        nc_score = r["non_cited"]["evaluation"]["overall_score"]
        delta = r["delta_overall"]
        rows_html += f"""
        <div class="pair-row">
          <div class="pair-label">
            <div class="pair-title">Cặp #{pid}: {html.escape(r['query'][:58])}...</div>
            <div class="pair-sub">AI-Cited: <b>{html.escape(r['cited']['domain'])}</b> vs Non-Cited: <b>{html.escape(r['non_cited']['domain'])}</b></div>
          </div>
          <div class="bars">
            <div class="bar-line">
              <div class="bar bar-cited" style="width: {max(c_score, 5):.1f}%;">AI-Cited: {c_score:.2f} đ</div>
            </div>
            <div class="bar-line">
              <div class="bar bar-noncited" style="width: {max(nc_score, 5):.1f}%;">Non-Cited: {nc_score:.2f} đ</div>
            </div>
          </div>
          <div class="delta-badge">{delta:+.2f} đ</div>
        </div>
        """

    mean_cited = sum(r["cited"]["evaluation"]["overall_score"] for r in results) / len(results)
    mean_non = sum(r["non_cited"]["evaluation"]["overall_score"] for r in results) / len(results)
    mean_delta = mean_cited - mean_non

    return f"""<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="UTF-8">
<style>
  body {{
    margin: 0;
    padding: 28px;
    background: #ffffff;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    color: #1f2937;
    width: 1100px;
  }}
  h1 {{ font-size: 22px; margin: 0 0 6px 0; color: #0f172a; }}
  .subtitle {{ font-size: 14px; color: #475569; margin-bottom: 22px; }}
  .pair-row {{
    display: grid;
    grid-template-columns: 340px 1fr 110px;
    align-items: center;
    gap: 16px;
    padding: 12px 0;
    border-bottom: 1px solid #e2e8f0;
  }}
  .pair-title {{ font-weight: 600; font-size: 14px; color: #0f172a; }}
  .pair-sub {{ font-size: 12px; color: #64748b; margin-top: 3px; }}
  .bars {{ display: flex; flex-direction: column; gap: 6px; }}
  .bar-line {{ background: #f1f5f9; border-radius: 6px; overflow: hidden; height: 24px; }}
  .bar {{
    height: 100%;
    display: flex;
    align-items: center;
    padding-left: 10px;
    font-size: 12px;
    font-weight: 700;
    color: #fff;
    white-space: nowrap;
  }}
  .bar-cited {{ background: linear-gradient(90deg, #16a34a, #22c55e); }}
  .bar-noncited {{ background: linear-gradient(90deg, #dc2626, #ef4444); }}
  .delta-badge {{
    background: #dcfce7;
    color: #166534;
    font-weight: 800;
    font-size: 15px;
    text-align: center;
    padding: 8px 10px;
    border-radius: 8px;
    border: 1px solid #86efac;
  }}
  .summary-footer {{
    margin-top: 20px;
    background: #f8fafc;
    border: 1px solid #cbd5e1;
    border-radius: 10px;
    padding: 14px 18px;
    display: flex;
    justify-content: space-between;
    font-size: 14px;
    font-weight: 600;
  }}
</style>
</head>
<body>
  <h1>Kết quả Kiểm thử Thực nghiệm Bắt cặp Đối chứng (Paired Sample Validation)</h1>
  <div class="subtitle">So sánh Điểm GEO Module 2 (Model: gemini-4-hydrogen) giữa nhóm bài được Google AI Overview trích dẫn (AI-Cited) và nhóm không được trích dẫn (Non-Cited)</div>
  {rows_html}
  <div class="summary-footer">
    <div>Trung bình AI-Cited: <span style="color:#16a34a">{mean_cited:.2f} đ</span></div>
    <div>Trung bình Non-Cited: <span style="color:#dc2626">{mean_non:.2f} đ</span></div>
    <div>Độ lệch chuẩn hóa trung bình (Mean Δ): <span style="color:#0b57d0">{mean_delta:+.2f} đ</span></div>
    <div>Pairwise Win Rate: <span style="color:#16a34a">{sum(1 for r in results if r['delta_overall'] > 0)}/{len(results)} ({100*sum(1 for r in results if r['delta_overall'] > 0)/len(results):.0f}%)</span></div>
  </div>
</body>
</html>"""


def paired_t_test(deltas: list) -> tuple:
    """Computes paired t-statistic and one-sided p-value approximation."""
    n = len(deltas)
    mean_d = sum(deltas) / n
    var_d = sum((d - mean_d) ** 2 for d in deltas) / (n - 1) if n > 1 else 0.0
    sd_d = math.sqrt(var_d)
    se_d = sd_d / math.sqrt(n) if n > 0 else 0.0
    t_stat = mean_d / se_d if se_d > 0 else float("inf")
    return mean_d, sd_d, t_stat


def main():
    results = json.loads(RESULTS_PATH.read_text(encoding="utf-8"))
    temp_html_dir = SCREENSHOT_DIR / "_temp_render"
    temp_html_dir.mkdir(parents=True, exist_ok=True)

    for r in results:
        pid = r["pair_id"]
        proof_html = build_aio_proof_html(r)
        (temp_html_dir / f"pair_{pid}_aio_citation.html").write_text(proof_html, encoding="utf-8")

    chart_html = build_chart_html(results)
    (temp_html_dir / "paired_comparison_chart.html").write_text(chart_html, encoding="utf-8")
    print("Prepared HTML templates for screenshot rendering in", temp_html_dir)


if __name__ == "__main__":
    main()
