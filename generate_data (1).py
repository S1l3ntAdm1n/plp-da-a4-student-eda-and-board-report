import numpy as np
import pandas as pd


def generate_student_data(
    output_path: str = "student_performance.csv", seed: int = 55
) -> pd.DataFrame:
    """Generate synthetic county student performance dataset (1,200 rows, seed 55)."""
    rng = np.random.default_rng(seed)
    n = 1200

    counties = ["Nairobi", "Kisumu", "Nakuru", "Mombasa", "Uasin Gishu", "Machakos"]
    school_types = ["Public", "Private"]
    genders = ["Female", "Male"]

    county = rng.choice(counties, n, p=[0.24, 0.16, 0.16, 0.16, 0.14, 0.14])
    school_type = rng.choice(school_types, n, p=[0.65, 0.35])
    gender = rng.choice(genders, n, p=[0.50, 0.50])

    attendance_rate = np.clip(
        rng.normal(loc=84.0, scale=9.5, size=n)
        + np.where(school_type == "Private", 3.5, -1.5),
        45.0,
        100.0,
    ).round(1)

    study_hours = np.clip(
        rng.normal(loc=11.0, scale=4.2, size=n)
        + np.where(school_type == "Private", 1.2, -0.5),
        1.0,
        30.0,
    ).round(1)
    # Inject a few high study-hour outliers
    outlier_idx = rng.choice(n, 6, replace=False)
    study_hours[outlier_idx] = rng.uniform(26.5, 32.0, size=6).round(1)

    base_ability = (
        42.0
        + 0.24 * attendance_rate
        + 1.35 * np.minimum(study_hours, 24.0)
        + np.where(school_type == "Private", 4.5, 0.0)
        + np.where(county == "Kisumu", -2.5, 0.0)
        + np.where(county == "Machakos", -1.5, 0.0)
    )

    math_score = np.clip(base_ability + rng.normal(0, 8.5, n), 15, 100).round(1)
    english_score = np.clip(
        base_ability + np.where(gender == "Female", 1.5, 0.0) + rng.normal(0, 7.5, n),
        15,
        100,
    ).round(1)
    science_score = np.clip(base_ability + rng.normal(0, 8.0, n), 15, 100).round(1)

    df = pd.DataFrame({
        "student_id": [f"STU{i:04d}" for i in range(1, n + 1)],
        "gender": gender,
        "school_type": school_type,
        "county": county,
        "attendance_rate": attendance_rate,
        "study_hours": study_hours,
        "math_score": math_score,
        "english_score": english_score,
        "science_score": science_score,
    })
    df.to_csv(output_path, index=False)
    return df


def generate_duka_data(
    output_path: str = "duka_sales.csv", seed: int = 2026
) -> pd.DataFrame:
    """Generate Duka Electronics sales records for Jan-Jun 2026 (1,000 rows, seed 2026)."""
    rng_duka = np.random.default_rng(seed)
    n_duka = 1000
    products = {
        "Phone": 15000,
        "Laptop": 65000,
        "Headphones": 2500,
        "Tablet": 28000,
        "Charger": 1200,
    }

    sales = pd.DataFrame({
        "order_id": range(1001, 1001 + n_duka),
        "order_date": pd.to_datetime("2026-01-01")
        + pd.to_timedelta(rng_duka.integers(0, 180, n_duka), unit="D"),
        "branch": rng_duka.choice(
            ["Nairobi", "Mombasa", "Kisumu", "Nakuru", "Eldoret"],
            n_duka,
            p=[0.4, 0.2, 0.15, 0.15, 0.1],
        ),
        "product": rng_duka.choice(list(products), n_duka),
        "quantity": rng_duka.integers(1, 6, n_duka),
        "channel": rng_duka.choice(
            ["In-store", "Online", "Phone order"],
            n_duka,
            p=[0.55, 0.35, 0.10],
        ),
    })
    sales["unit_price"] = sales["product"].map(products)
    sales.to_csv(output_path, index=False)
    return sales


def main() -> None:
    generate_student_data()
    generate_duka_data()


if __name__ == "__main__":
    main()
