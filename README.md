# Udemy Archiver

A production-grade Python package that automates downloading and archiving Udemy course content — engineered for scalability, reliability, and minimal footprint.

## Features

- Authenticates via browser cookies (no credentials stored)
- Recursively discovers enrolled courses via Udemy API
- Detects and skips DRM-protected assets
- Downloads static and HLS video content
- Archives courses into structured ZIPs with transactional safety

## Usage

```bash
python main.py --course-url "https://udemy.com/course/python-masterclass" --output "./archives"
```

## Design Principles

- Separation of concerns (API, auth, download, archive)
- Resilient transactional flow (no corrupt ZIPs)
- Optimized I/O footprint using tempfiles + stream appends
