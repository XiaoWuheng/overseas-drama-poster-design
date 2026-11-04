#!/usr/bin/env python3
"""Read image metadata, copy selected posters unchanged, and package local deliverables."""
from __future__ import annotations
import argparse
import hashlib
import html
import json
from pathlib import Path
import re
import shutil
import struct
import sys
from urllib.parse import quote
import zipfile

SOF_MARKERS = {0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7,
               0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF}


def dimensions(path: Path) -> tuple[int, int]:
    with path.open("rb") as stream:
        head = stream.read(24)
        if head[:8] == b"\x89PNG\r\n\x1a\n" and head[12:16] == b"IHDR":
            width, height = struct.unpack(">II", head[16:24])
        elif head[:2] == b"\xff\xd8":
            stream.seek(2)
            while True:
                byte = stream.read(1)
                if not byte:
                    raise ValueError(f"Missing JPEG dimensions: {path}")
                if byte != b"\xff":
                    continue
                marker = stream.read(1)
                while marker == b"\xff":
                    marker = stream.read(1)
                if not marker:
                    raise ValueError(f"Truncated JPEG: {path}")
                code = marker[0]
                if code in {0x00, 0xD8, 0x01} or 0xD0 <= code <= 0xD7:
                    continue
                if code in {0xD9, 0xDA}:
                    raise ValueError(f"JPEG has no supported size header: {path}")
                raw_length = stream.read(2)
                if len(raw_length) != 2:
                    raise ValueError(f"Truncated JPEG segment: {path}")
                length = struct.unpack(">H", raw_length)[0]
                if length < 2:
                    raise ValueError(f"Invalid JPEG segment length: {path}")
                if code in SOF_MARKERS:
                    data = stream.read(5)
                    if len(data) != 5:
                        raise ValueError(f"Truncated JPEG frame: {path}")
                    _, height, width = struct.unpack(">BHH", data)
                    break
                stream.seek(length - 2, 1)
        else:
            raise ValueError(f"Only PNG/JPEG metadata are supported; image was not converted: {path}")
    if width <= 0 or height <= 0:
        raise ValueError(f"Invalid image dimensions: {path}")
    return width, height


def digest(path: Path) -> str:
    checksum = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            checksum.update(chunk)
    return checksum.hexdigest()


def safe_name(value: str) -> str:
    result = re.sub(r'[<>:"/\\|?*\x00-\x1f]', "-", str(value)).strip(" .")
    return result[:80].rstrip(" .") or "poster"


def source_file(raw: str, base: Path) -> Path:
    if not isinstance(raw, str) or not raw.strip():
        raise ValueError("Every source path must be a non-empty string")
    path = Path(raw).expanduser()
    if not path.is_absolute():
        path = base / path
    path = path.resolve()
    if not path.is_file():
        raise ValueError(f"Source file is missing: {path}")
    return path


def build_gallery(project_title: str, records: list[dict], prompts: list[str]) -> str:
    sections = []
    for portrait, title in [(True, "竖版"), (False, "横版及方版")]:
        selected = [item for item in records if (item["width"] < item["height"]) == portrait]
        if not selected:
            continue
        cards = []
        for item in selected:
            uri = quote(item["file"], safe="/")
            label = html.escape(f'{item["id"]:02d} · {item["name"]}')
            hook = html.escape(item.get("hook", ""))
            policy = {"title_only": "仅剧名", "none": "无文字", "custom": "按任务要求"}[item["text_policy"]]
            cards.append(
                f'<article><a href="{uri}" target="_blank" rel="noopener">'
                f'<img src="{uri}" alt="{label}" loading="lazy"></a>'
                f'<h3>{label}</h3><p>{hook}</p>'
                f'<small>{item["width"]} × {item["height"]} · {item["aspect"]} · {policy}</small>'
                f'<p><a href="{uri}" download>保存原图 ↗</a></p></article>'
            )
        sections.append(
            f'<section><h2>{title} · {len(selected)} 张</h2>'
            f'<div class="grid {"portrait" if portrait else "landscape"}">'
            + "\n".join(cards) + "</div></section>"
        )
    prompt_links = " · ".join(
        f'<a href="{quote(path, safe="/")}">提示词 {i}</a>'
        for i, path in enumerate(prompts, 1)
    )
    title = html.escape(project_title)
    return f"""<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} 海报总览</title><style>
*{{box-sizing:border-box}}body{{margin:0;background:#f2efe9;color:#242c27;font-family:"Microsoft YaHei",sans-serif}}
main{{max-width:1500px;margin:auto;padding:42px 30px 64px}}header{{border-bottom:1px solid #cdcac1;padding-bottom:24px}}
h1{{font-size:30px;line-height:1.4;margin:12px 0}}header p,footer{{color:#667166;font-size:13px;line-height:1.8}}
h2{{font-size:23px;margin:32px 0 18px}}.grid{{display:grid;gap:24px}}.portrait{{grid-template-columns:repeat(3,minmax(0,1fr))}}
.landscape{{grid-template-columns:repeat(2,minmax(0,1fr))}}article{{min-width:0}}article>a{{display:block;background:#e4e1d9}}
img{{width:100%;height:auto;display:block}}h3{{font-size:15px;margin:13px 0 7px}}article p{{font-size:12px;line-height:1.7;margin:6px 0}}
small{{font-size:11px;color:#657168}}a{{color:#3b614b;text-underline-offset:3px}}footer{{margin-top:36px;border-top:1px solid #cdcac1;padding-top:18px}}
@media(max-width:850px){{.portrait{{grid-template-columns:repeat(2,minmax(0,1fr))}}.landscape{{grid-template-columns:1fr}}}}
@media(max-width:500px){{main{{padding:24px 15px}}h1{{font-size:24px}}.portrait{{grid-template-columns:1fr}}}}
</style></head><body><main><header><p>海报总览 · {len(records)} 张</p><h1>{title}</h1>
<p>点击图片查看完整原图。下方名称与说明属于总览页面，不写入海报图片。</p></header>
{''.join(sections)}<footer>{prompt_links}<br>图片以原文件交付，未在打包时转码或重采样。</footer></main></body></html>"""


def package(manifest_path: Path, output: Path) -> dict:
    manifest_path = manifest_path.resolve()
    data = json.loads(manifest_path.read_text(encoding="utf-8-sig"))
    posters = data.get("posters")
    if not isinstance(posters, list) or not posters:
        raise ValueError("posters must be a non-empty list")
    expected = data.get("expected_count")
    if type(expected) is not int or expected <= 0 or len(posters) != expected:
        raise ValueError(f"Expected count {expected!r} does not match {len(posters)} selected posters")
    base = manifest_path.parent
    output = output.resolve()
    ids, destinations, records, copies = set(), set(), [], []
    for item in posters:
        poster_id = item.get("id")
        if type(poster_id) is not int or poster_id <= 0 or poster_id in ids:
            raise ValueError("Each poster id must be a unique positive integer")
        ids.add(poster_id)
        source = source_file(item.get("path"), base)
        match = re.fullmatch(r"([1-9][0-9]*):([1-9][0-9]*)", str(item.get("aspect", "")))
        if not match:
            raise ValueError(f"Invalid aspect for poster {poster_id}; use positive integers such as 3:4")
        aw, ah = map(int, match.groups())
        width, height = dimensions(source)
        if width * ah != height * aw:
            raise ValueError(f"Aspect mismatch for poster {poster_id}: {width}x{height} vs {aw}:{ah}")
        policy = item.get("text_policy", "custom")
        if policy not in {"title_only", "none", "custom"}:
            raise ValueError(f"Unknown text_policy for poster {poster_id}: {policy}")
        name = str(item.get("name") or f"海报{poster_id}")
        with source.open("rb") as image_stream:
            signature = image_stream.read(8)
        suffix = ".png" if signature == b"\x89PNG\r\n\x1a\n" else ".jpg"
        group = {"title_only": "含剧名", "none": "无文字", "custom": "海报"}[policy]
        relative = f"{aw}比{ah}_{group}/{poster_id:02d}_{safe_name(name)}{suffix}"
        if relative in destinations:
            raise ValueError(f"Duplicate output path: {relative}")
        destinations.add(relative)
        records.append({
            "id": poster_id, "name": name, "file": relative, "path": relative, "source": str(source),
            "aspect": f"{aw}:{ah}", "width": width, "height": height,
            "text_policy": policy, "hook": str(item.get("hook", "")),
            "sha256": digest(source),
        })
        copies.append((source, relative))
    records.sort(key=lambda record: record["id"])
    prompts = []
    raw_prompts = data.get("prompt_files", [])
    if not isinstance(raw_prompts, list):
        raise ValueError("prompt_files must be a list of paths")
    for index, raw in enumerate(raw_prompts, 1):
        source = source_file(raw, base)
        relative = f"制作资料/提示词{index:02d}_{safe_name(source.name)}"
        prompts.append(relative)
        copies.append((source, relative))
    generated = ["海报总览.html", "交付清单.json", "尺寸核验.json", "海报完整包.zip"]
    for relative in [relative for _, relative in copies] + generated:
        if (output / relative).exists():
            raise ValueError(f"Output already exists; select a new version directory: {output / relative}")
    # All input/count/aspect checks happen before creating or copying output files.
    output.mkdir(parents=True, exist_ok=True)
    for source, relative in copies:
        target = output / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, target)
    for record in records:
        if digest(output / record["file"]) != record["sha256"]:
            raise ValueError(f"Copy hash mismatch: {record['file']}")
    title = str(data.get("project_title") or "海报")
    report = {
        "count": len(records),
        "metadata_checks": "Selected count, positive dimensions, exact aspect, byte-identical copy",
        "visual_or_text_checks_performed_by_script": False,
        "posters": [{key: item[key] for key in ("id", "file", "width", "height", "aspect", "sha256")}
                    for item in records],
    }
    output_manifest = {
        "project_title": title, "expected_count": expected,
        "prompt_files": prompts, "posters": records,
    }
    for filename, value in [("交付清单.json", output_manifest), ("尺寸核验.json", report)]:
        (output / filename).write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (output / "海报总览.html").write_text(build_gallery(title, records, prompts), encoding="utf-8")
    included = [relative for _, relative in copies] + generated[:-1]
    archive = output / "海报完整包.zip"
    with zipfile.ZipFile(archive, "x", compression=zipfile.ZIP_DEFLATED) as bundle:
        for relative in included:
            bundle.write(output / relative, arcname=relative)
    return {"count": len(records), "gallery": str(output / "海报总览.html"),
            "archive": str(archive), "metadata_report": str(output / "尺寸核验.json")}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()
    try:
        result = package(args.manifest, args.output_dir)
    except (ValueError, OSError, KeyError, TypeError, struct.error, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
