import os
from datetime import datetime

def save_report(tool_name, target, result_text):
    answer = input("Save report to file? (y/n): ").strip().lower()

    if answer == "n":
        print("Report not saved")
        return

    elif answer == "y":
        os.makedirs("scan_reports", exist_ok=True)

        current_time = datetime.now().strftime("%Y%m%d-%H%M%S")

        report_txt = "CYBERDASH Python Network Toolkit Report\n"
        report_txt += "========================================\n"
        report_txt += f"Tool: {tool_name}\n"
        report_txt += f"Target: {target}\n"
        report_txt += f"Time: {current_time}\n"
        report_txt += "========================================\n"
        report_txt += result_text

        safe_tool_name = tool_name.replace(" ", "_")
        safe_target = target.replace("/", "_").replace(":", "_").replace(" ", "_")
        file_path = f"scan_reports/{safe_tool_name}_{safe_target}_{current_time}.txt"

        with open(file_path, "w", encoding="utf-8") as file:
            file.write(report_txt)

        print("Saved report", file_path)

    else:
        print("Invalid answer. Report not saved")



def list_reports():
    print("You selected: List Reports")

    print()

    if os.path.exists("scan_reports"):
        reports = sorted(os.listdir("scan_reports"))

        if len(reports) == 0:
            print("No reports found")
        else:
            print("Saved reports:")

            for report in reports:
                print(report)

    else:
        print("No reports folder found")

    print()

    input("Press Enter to continue...")

def delete_reports():
    print("You selected: Delete Report")

    print()

    if os.path.exists("scan_reports"):
        reports = sorted(os.listdir("scan_reports"))

        if len(reports) == 0:
            print("No reports found")
        else:
            print("Saved reports:")

            for index, report in enumerate(reports):
                print(f"[{index + 1}] {report}")

            try:
                print()
                choice = int(input("Which report do you want to delete? Enter number: "))

                if choice < 1 or choice > len(reports):
                    print("Invalid number")
                    input("Press Enter to continue...")
                    return

                selected_report = reports[choice - 1]
                file_path = f"scan_reports/{selected_report}"

                os.remove(file_path)

                print("Report deleted:", selected_report)

            except ValueError:
                print("Please enter a valid number")

    else:
        print("No reports folder found")

    input("Press Enter to continue...")
    print()