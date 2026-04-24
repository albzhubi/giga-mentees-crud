import argparse
import sys

from psycopg.errors import UniqueViolation, ForeignKeyViolation

from queries import (
    create_mentee,
    list_mentees,
    update_mentee,
    delete_mentee,
    average_score_per_mentee,
    mentees_below_threshold,
    assessment_summary,
    record_assessment_with_scores,
)


def parse_scores(score_items):
    scores = {}

    for item in score_items:
        try:
            email, score = item.split(":")
            scores[email] = int(score)
        except ValueError:
            raise ValueError(
                "Scores must be written like email@example.com:85")

    return scores


def run():
    parser = argparse.ArgumentParser(description="GigaAcademy Mentees Tracker")
    subparsers = parser.add_subparsers(dest="group")

    # ---------------- MENTEE COMMANDS ----------------
    mentee_parser = subparsers.add_parser("mentee")
    mentee_subparsers = mentee_parser.add_subparsers(
        dest="action", required=True)

    add = mentee_subparsers.add_parser("add")
    add.add_argument("--name", required=True)
    add.add_argument("--email", required=True)
    add.add_argument("--cohort", required=True)

    mentee_subparsers.add_parser("list")

    update = mentee_subparsers.add_parser("update")
    update.add_argument("id", type=int)
    update.add_argument("--cohort", required=True)

    delete = mentee_subparsers.add_parser("delete")
    delete.add_argument("id", type=int)

    # ---------------- REPORT COMMANDS ----------------
    report_parser = subparsers.add_parser("report")
    report_subparsers = report_parser.add_subparsers(
        dest="action", required=True)

    report_subparsers.add_parser("averages")

    below = report_subparsers.add_parser("below")
    below.add_argument("--threshold", type=float, required=True)

    report_subparsers.add_parser("assessments")

    # ---------------- ASSESSMENT COMMANDS ----------------
    assessment_parser = subparsers.add_parser("assessment")
    assessment_subparsers = assessment_parser.add_subparsers(
        dest="action", required=True)

    record = assessment_subparsers.add_parser("record")
    record.add_argument("--title", required=True)
    record.add_argument("--max", type=int, required=True)
    record.add_argument("--date", required=True)
    record.add_argument("--scores", nargs="+", required=True)

    args = parser.parse_args()

    if args.group is None:
        parser.print_help()
        return

    try:
        if args.group == "mentee":
            if args.action == "add":
                new_id = create_mentee(args.name, args.email, args.cohort)
                print(f"Mentee added with id {new_id}.")

            elif args.action == "list":
                mentees = list_mentees()
                for m in mentees:
                    print(
                        f"ID: {m[0]} | Name: {m[1]} | Email: {m[2]} | Cohort: {m[3]} | Date: {m[4]}")

            elif args.action == "update":
                updated = update_mentee(args.id, args.cohort)
                if updated:
                    print("Mentee updated.")
                else:
                    print("No mentee found with that id.")
                    sys.exit(1)

            elif args.action == "delete":
                deleted = delete_mentee(args.id)
                if deleted:
                    print("Mentee deleted.")
                else:
                    print("No mentee found with that id.")
                    sys.exit(1)

        elif args.group == "report":
            if args.action == "averages":
                rows = average_score_per_mentee()
                for row in rows:
                    print(f"{row[0]} | Average: {row[1]}%")

            elif args.action == "below":
                rows = mentees_below_threshold(args.threshold)
                for row in rows:
                    print(f"{row[0]} | Average: {row[1]}%")

            elif args.action == "assessments":
                rows = assessment_summary()
                for row in rows:
                    print(
                        f"{row[0]} | Taken by: {row[1]} | "
                        f"High: {row[2]} | Low: {row[3]} | Avg: {row[4]}"
                    )

        elif args.group == "assessment":
            if args.action == "record":
                scores = parse_scores(args.scores)

                assessment_id = record_assessment_with_scores(
                    args.title,
                    args.max,
                    args.date,
                    scores,
                )

                print(f"Assessment recorded with id {assessment_id}.")

    except UniqueViolation:
        print("Error: This email already exists.")
        sys.exit(1)

    except ForeignKeyViolation:
        print("Error: Invalid reference (mentee or assessment not found).")
        sys.exit(1)

    except ValueError as e:
        print(f"Error: {e}")
        sys.exit(1)

    except Exception as e:
        print(f"Unexpected error: {e}")
        sys.exit(1)
