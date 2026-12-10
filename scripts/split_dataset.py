# Bản nháp do AI hỗ trợ soạn. Sinh viên phải đọc, hiểu và chỉnh sửa trước khi nộp.
"""Tách file CSV thành train.csv và test.csv trước khi đưa vào SageMaker Canvas."""

import argparse
import json
import sys
from pathlib import Path

import pandas as pd
from sklearn.model_selection import train_test_split


def parse_args() -> argparse.Namespace:
    """Đọc tham số dòng lệnh."""
    parser = argparse.ArgumentParser(
        description="Tách dataset CSV thành train.csv, test.csv và split_report.json."
    )
    parser.add_argument("--input", required=True, help="Đường dẫn tới file CSV đầu vào.")
    parser.add_argument("--target", required=True, help="Tên cột mục tiêu (target).")
    parser.add_argument(
        "--test-size",
        type=float,
        default=0.2,
        help="Tỷ lệ tập test (mặc định: 0.2).",
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=42,
        help="Random seed để tái lập kết quả tách (mặc định: 42).",
    )
    parser.add_argument(
        "--output-dir",
        default="data",
        help="Thư mục lưu train.csv, test.csv và split_report.json (mặc định: data/).",
    )
    return parser.parse_args()


def class_distribution(series: pd.Series) -> dict[str, int]:
    """Đếm số lượng mẫu theo từng lớp của cột mục tiêu."""
    counts = series.value_counts(dropna=False)
    return {str(label): int(count) for label, count in counts.items()}


def main() -> int:
    """Thực thi tách dữ liệu và ghi báo cáo thống kê."""
    args = parse_args()
    input_path = Path(args.input)

    if not input_path.is_file():
        print(f"Lỗi: không tìm thấy file đầu vào '{input_path}'.", file=sys.stderr)
        return 1

    try:
        df = pd.read_csv(input_path)
    except Exception as exc:
        print(f"Lỗi: không thể đọc file CSV '{input_path}': {exc}", file=sys.stderr)
        return 1

    if args.target not in df.columns:
        cols = ", ".join(map(str, df.columns))
        print(
            f"Lỗi: không tìm thấy cột mục tiêu '{args.target}' trong file CSV. "
            f"Các cột hiện có: {cols}",
            file=sys.stderr,
        )
        return 1

    if not (0.0 < args.test_size < 1.0):
        print("Lỗi: --test-size phải nằm trong khoảng (0, 1).", file=sys.stderr)
        return 1

    # Thử tách phân tầng (stratify) theo cột mục tiêu; nếu không hợp lệ thì tách thường và cảnh báo.
    stratify_col = df[args.target]
    used_stratify = True
    try:
        train_df, test_df = train_test_split(
            df,
            test_size=args.test_size,
            random_state=args.seed,
            stratify=stratify_col,
        )
    except ValueError as exc:
        used_stratify = False
        print(
            f"Cảnh báo: không thể stratify theo cột '{args.target}' ({exc}). "
            "Chuyển sang tách ngẫu nhiên không stratify.",
            file=sys.stderr,
        )
        train_df, test_df = train_test_split(
            df,
            test_size=args.test_size,
            random_state=args.seed,
            stratify=None,
        )

    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    train_path = output_dir / "train.csv"
    test_path = output_dir / "test.csv"
    report_path = output_dir / "split_report.json"

    train_df.to_csv(train_path, index=False)
    test_df.to_csv(test_path, index=False)

    # Chỉ ghi thống kê tổng hợp vào split_report.json, không ghi nội dung dữ liệu.
    missing_by_col = {str(col): int(df[col].isna().sum()) for col in df.columns}
    report = {
        "input_file": input_path.name,
        "target_column": args.target,
        "test_size": args.test_size,
        "seed": args.seed,
        "stratified": used_stratify,
        "input_shape": {"rows": int(df.shape[0]), "columns": int(df.shape[1])},
        "train_shape": {"rows": int(train_df.shape[0]), "columns": int(train_df.shape[1])},
        "test_shape": {"rows": int(test_df.shape[0]), "columns": int(test_df.shape[1])},
        "train_class_distribution": class_distribution(train_df[args.target]),
        "test_class_distribution": class_distribution(test_df[args.target]),
        "missing_values_by_column": missing_by_col,
    }

    with report_path.open("w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)

    print(f"Đã tách thành công: {train_path} ({len(train_df)} dòng), {test_path} ({len(test_df)} dòng).")
    print(f"Đã ghi báo cáo: {report_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
