import yaml
import re
import os

# Program committee memberships: one file per invitation in _service/. Entries
# for the same venue/role/track are grouped into a single line so that a venue
# that invites you back shows as "2025, 2026" rather than twice.

def load_entries(root_dir):
    entries = []
    for filename in os.listdir(root_dir):
        try:
            if not filename.endswith('.md'):
                continue
            with open(os.path.join(root_dir, filename), 'r') as f:
                content = f.read()
                yaml_content = re.search(r'^---\s*(.*?)\s*---', content, re.DOTALL).group(1)
                data = yaml.safe_load(yaml_content)
                entries.append(data)
        except Exception as e:
            print(f"Warning: Issues processing {filename}")
            raise e
    return entries


def generate_latex_entry(venue, role, track, years):
    position = role if track is None else role + ", " + track + " Track"
    dates = ", ".join(str(year) for year in years)
    return "\\cvhonor {" + venue + "}{" + position + "}{" + "}{" + dates + "}"


def process_committees(root_dir):
    grouped = {}
    for data in load_entries(root_dir):
        key = (data['venue'], data['role'], data.get('track'))
        grouped.setdefault(key, []).append(data['year'])

    items = []
    for (venue, role, track), years in grouped.items():
        years = sorted(years, reverse=True)
        items.append((years[0], venue, generate_latex_entry(venue, role, track, years)))

    # Most recent first; ties broken by venue name so the output is stable.
    items.sort(key=lambda x: (-x[0], x[1]))

    string = "\n\n\\begin{cvhonors}\n\n"
    string += "\n\n".join(item[2] for item in items)
    string += "\n\n\\end{cvhonors}"
    return string


def process_reviewing(data_file):
    with open(data_file, 'r') as f:
        venues = yaml.safe_load(f)

    string = "\n\n\\begin{small} \\color{black}\n"
    string += " \\\\\n".join(venues)
    # The small block carries no trailing skip of its own, so without this the
    # next \cvsection heading sits flush against the last venue.
    string += " \\\\\n\\end{small}\n\n\\vspace{4mm}\n"
    return string


out_file = "../cv/service_py.tex"

string = "\\cvsection{Professional Service}"

string += "\n\n\\cvsubsection{Program Committees}"
string += process_committees("../../_service/")

string += "\n\n\\cvsubsection{Journal and Conference Reviewing}"
string += process_reviewing("../../_data/reviewing.yml")

with open(out_file, 'w') as f:
    f.write(string)
