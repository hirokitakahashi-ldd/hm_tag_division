import streamlit as st
import csv
import io

MAX_TAGS = 30

st.set_page_config(page_title="チケットCSV変換ツール", page_icon="🎫")
st.title("🎫 チケットCSV変換ツール")
st.write("Tags列をTags-1〜Tags-30に自動分割します。")

uploaded = st.file_uploader("CSVファイルをアップロード", type=["csv"])

if uploaded:
    # 読み込み
    content = uploaded.read().decode("utf-8")
    reader = csv.DictReader(io.StringIO(content))

    base_fields = [
        "Short ID", "Status", "Time of Event", "Event Type",
        "Site Name", "Site ID", "Device ID",
        "Alert Name", "Alert ID",
    ]
    tag_fields = [f"Tags-{i+1}" for i in range(MAX_TAGS)]
    tail_fields = ["Claimed At", "Closed At"]
    fieldnames = base_fields + tag_fields + tail_fields

    output = io.StringIO()
    writer = csv.DictWriter(output, fieldnames=fieldnames)
    writer.writeheader()

    rows = []
    for row in reader:
        tags_raw = (row.get("Tags") or "").strip()
        parts = [x.strip() for x in tags_raw.split(",")] if tags_raw else []
        out_row = {f: row.get(f, "") for f in base_fields + tail_fields}
        for i in range(MAX_TAGS):
            out_row[f"Tags-{i+1}"] = parts[i] if i < len(parts) else ""
        writer.writerow(out_row)
        rows.append(out_row)

    st.success(f"✅ {len(rows)} 件のデータを変換しました")
    st.dataframe(rows, use_container_width=True)

    st.download_button(
        label="📥 変換済みCSVをダウンロード",
        data=output.getvalue().encode("utf-8"),
        file_name="new_tickets.csv",
        mime="text/csv",
    )
