#!/usr/bin/env bash
# Tạo nhãn cho GitHub Issues (Thực hành 5.1). Cần GitHub CLI: gh auth login
# Chạy trong thư mục kho:  bash .github/tao-nhan.sh
set -e
tao() { gh label create "$1" --color "$2" --description "$3" --force; }
tao "bug"               "d73a4a" "Lỗi phần mềm"
tao "severity:critical" "b60205" "Hệ thống/chức năng chính không dùng được, không có cách khác"
tao "severity:high"     "d93f0b" "Chức năng quan trọng sai, có cách khác nhưng khó"
tao "severity:medium"   "fbca04" "Chức năng phụ sai, ảnh hưởng vừa"
tao "severity:low"      "c2e0c6" "Lỗi nhỏ: giao diện, chính tả"
tao "priority:P1"       "5319e7" "Sửa ngay"
tao "priority:P2"       "7057ff" "Sửa trong bản phát hành này"
tao "priority:P3"       "a295ff" "Sửa khi có thời gian"
tao "priority:P4"       "d4c5f9" "Có thể hoãn"
tao "status:fixed"      "0e8a16" "Lập trình viên đã sửa, chờ kiểm thử lại"
tao "status:retest"     "1d76db" "Đang kiểm thử lại"
tao "duplicate"         "cfd3d7" "Trùng với issue khác"
tao "wontfix"           "ffffff" "Không sửa"
echo "Đã tạo xong nhãn."
