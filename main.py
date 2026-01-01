"""CLI entry point and orchestration logic."""
import argparse, os
from src.auth import get_session
from src.api import UdemyAPI
from src.downloader import download_asset, download_hls_stream
from src.archiver import CourseArchiver

def main():
    parser = argparse.ArgumentParser(description="Udemy Archiver CLI")
    parser.add_argument("--course-id", required=True)
    parser.add_argument("--output", default="./archives")
    args = parser.parse_args()

    os.makedirs(args.output, exist_ok=True)
    session = get_session()
    api = UdemyAPI(session)

    course = next((c for c in api.iter_subscribed_courses() if str(c["id"]) == args.course_id), None)
    if not course:
        raise SystemExit("Course not found or not subscribed.")

    print(f"[+] Archiving: {course['title']}")
    archive_path = os.path.join(args.output, f"{course['title']}.zip")
    archiver = CourseArchiver(archive_path)

    for item in api.get_curriculum(course["id"]):
        asset = item["asset"]
        if asset.get("drm"):
            print(f"[!] Skipping DRM-protected asset: {asset['title']}")
            continue

        chapter_dir = item["chapter"].replace("/", "_")
        filename = f"{chapter_dir}/{asset['title']}.mp4"
        temp_path = os.path.join(args.output, f"tmp_{asset['id']}.mp4")

        if asset["asset_type"] == "Video":
            download_hls_stream(asset["url"], temp_path)
        else:
            download_asset(asset["url"], temp_path)

        archiver.add_file(temp_path, filename)

    archiver.close()
    print(f"[✓] Completed → {archive_path}")

if __name__ == "__main__":
    main()
