import csv
import json
import logging
from pathlib import Path
from sqlalchemy import func, select
from app.core.database import SessionLocal
from app.models.feedback import Feedback

logger = logging.getLogger(__name__)
OUTPUT_DIR = Path("outputs")

def generate_report() -> dict:
    OUTPUT_DIR.mkdir(exist_ok=True)
    with SessionLocal() as db:
        total, average = db.execute(
            select(func.count(Feedback.id), func.avg(Feedback.rating))
        ).one()
        grouped = db.execute(
            select(Feedback.source, func.count(Feedback.id), func.avg(Feedback.rating))
            .group_by(Feedback.source).order_by(Feedback.source)
        ).all()

    summary = {
        "total_feedback": int(total),
        "overall_average_rating": round(float(average), 2) if average is not None else None,
        "by_source": [
            {"source": source, "count": int(count), "average_rating": round(float(avg), 2)}
            for source, count, avg in grouped
        ],
    }
    json_path = OUTPUT_DIR / "feedback_summary.json"
    csv_path = OUTPUT_DIR / "feedback_by_source.csv"
    json_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    with csv_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=["source", "count", "average_rating"])
        writer.writeheader()
        writer.writerows(summary["by_source"])
    logger.info("Generated analytics report: records=%s", summary["total_feedback"])
    return summary

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    generate_report()
