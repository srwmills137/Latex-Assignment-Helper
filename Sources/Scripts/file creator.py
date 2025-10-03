import json
import os

# Load the data from the JSON file
data = None

with open("Sources\\Scripts\\file creator.json", "r") as info:
    data = json.load(info)

course = data["course"]
assignment = data["assignment"]
questions = data["questions"]
packages = data["packages"]
macros = data["macros"]

directory = f"Courses/{course}/Assignment {assignment}"

# Create directory if needed
if not os.path.exists(directory):
    os.makedirs(directory)

# Create main.tex file
with open(f"{directory}/main.tex", "w") as main:
    main_string = ""
    main_string += f"\\documentclass{{article}}\n\n\\usepackage[letterpaper, margin=3cm]{{geometry}}\n\\usepackage{{fancyhdr}}\n\n"
    for package in packages:
        main_string += f"\\usepackage{{{package}}}\n"
    main_string += f"\n\\input{{../../../Sources/Macros/Questions.tex}}\n"
    for macro in macros:
        main_string += f"\\input{{../../../Sources/Macros/{macro}.tex}}\n"
    main_string += f"\n\\pagestyle{{fancy}}\n\\chead{{{{\\bf {course}}} - Assignment {assignment} \\\\ Question \\thequestion}}\n\\setlength{{\\headheight}}{{23pt}}\n\\fancyfoot[C]{{\\thepage}}\n\n\\begin{{document}}\n\n"
    main_string += f"\\newcounter{{question}}\n\\newcounter{{questionpart}}[question]\n\n"
    for i in range(1, questions + 1):
        main_string += f"\\include{{Question {i}.tex}}\n\n"
    main_string += f"\\end{{document}}\n"
    main.write(main_string)

# Create question files
for i in range(1, questions + 1):
    with open(f"{directory}/Question {i}.tex", "w") as question:
        question_string = "\\Question\n\n\n\n\\Solution\n\n\n\n\\newpage\n"
        question.write(question_string)