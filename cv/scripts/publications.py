import yaml
import re
import os
from datetime import datetime

my_name = "Fernando Zhapa-Camacho"

# Function to bold your name in the author list
def bold_my_name(authors, my_name):
    # Split the authors by comma
    authors_list = [author.strip() for author in authors.split(',')]
    
    # Bold your name in the list
    authors_list = [
        r"\honorpositionstyle{" + author + "}" if my_name in author else author 
        for author in authors_list
    ]
    
    return ', '.join(authors_list)

# Function to generate the LaTeX entry
def generate_latex_entry(data, my_name):
    authors_bolded = bold_my_name(data['authors'], my_name)
    date_str = data['date']
    year = date_str.split(' ')[-1]

    # Parse the date to get a sortable key (year, month)
    try:
        date_obj = datetime.strptime(date_str, '%b %Y')
        sort_key = (date_obj.year, date_obj.month)
    except:
        # If parsing fails, fallback to year only
        sort_key = (int(year), 0)

    # Format the LaTeX entry
    if not 'venue' in data:
        data['venue'] = "Preprint"
    latex_entry = "\\cvpub{" + authors_bolded + ". " + year + ". " + data['title'] + ". " + data['venue'] + ".}"

    return sort_key, latex_entry

# One website entry can stand for several published versions of the same work
# (see `also_in:` in the front matter). The CV lists each version separately, so
# every version becomes its own \cvpub line, inheriting whatever it does not
# override from the parent entry.
def generate_latex_entries(data, my_name):
    versions = data.get('also_in') or []
    base = {k: v for k, v in data.items() if k != 'also_in'}
    entries = [generate_latex_entry(dict(base), my_name)]
    for version in versions:
        entries.append(generate_latex_entry({**base, **version}, my_name))
    return entries

def process_subsection(root_dir, subsection_name):
    published_items = []

    for filename in os.listdir(root_dir):
        try:
            if not filename.endswith('.md'):
                continue
            with open(os.path.join(root_dir, filename), 'r') as f:
                content = f.read()
                yaml_content = re.search(r'^---\s*(.*?)\s*---', content, re.DOTALL).group(1)
                data = yaml.safe_load(yaml_content)

                published_items.extend(generate_latex_entries(data, my_name))
        except Exception as e:
            print(f"Warning: could not process {filename}: {type(e).__name__}: {e}")
    if not published_items:
        return ""

    published_items.sort(reverse=True, key=lambda x: x[0])
    published_items = [item[1] for item in published_items]

    string = "\n\n\\cvsubsection{" + subsection_name + "}"
    string += "\n\n\\begin{cvpubs}\n\n"
    string += "\n\n".join(published_items)
    string += "\n\n\\end{cvpubs}"
    return string
    
out_file = "../cv/publications_py.tex"



pub_sections = {"Preprints": "_preprints",
                "Selected": "_selected_publications",
                "Additional": "_publications"
                }


string = "\\cvsection{Publications}"

for section_name, section_dir in pub_sections.items():
    section_dir = f"../../{section_dir}"
    string += process_subsection(section_dir, section_name)
            
with open(out_file, 'w') as f:
    f.write(string)
