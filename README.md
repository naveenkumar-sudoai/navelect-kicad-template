# ⚡ Navelect KiCad Template

A professional, automated KiCad project template optimized for JLCPCB/LCSC component sourcing. This template eliminates the manual friction of creating new projects, searching for symbols, and linking footprints. It is specifically designed for rapid prototyping of Power Electronics, Microcontroller, and Dev boards.

## 🚀 Features
* **Pre-linked Libraries:** The `sym-lib-table` and `fp-lib-table` are pre-configured with relative paths (`${KIPRJMOD}`), making the template fully portable.
* **Automated Project Generation:** A bash script clones the template, renames the project files, and sets up the directory structure instantly.
* **LCSC/EasyEDA Automation:** A Python script reads a list of LCSC part numbers and automatically downloads the symbols, footprints, and 3D models directly into the project's `libs/` folder using `easyeda2kicad`.

---

## 🛠️ Prerequisites
1. **KiCad** (v7 or v8 recommended)
2. **Python 3.x**
3. **easyeda2kicad** (Installed globally or in your virtual environment)
   ```bash
   pip install easyeda2kicad
   ```

---

## 📂 Repository Structure
```text
navelect-kicad-template/
├── scripts/
│   ├── import_lcsc.py         # Fetches parts from LCSC
│   └── new_project.sh         # Generates a new project from the template
├── template_files/            # The master template files (DO NOT EDIT directly)
│   ├── libs/                  # Contains the .kicad_sym, .pretty, and .3dshapes
│   ├── navelect_template.kicad_pro
│   ├── navelect_template.kicad_sch
│   ├── navelect_template.kicad_pcb
│   ├── sym-lib-table
│   └── fp-lib-table
├── components.txt             # List of LCSC parts to import for the current project
└── README.md
```

---

## 📖 How to Use (Step-by-Step)

### Step 1: Create a New Project
Navigate to the folder where you want your new board to live (e.g., `~/PROJECTS/`), and run the generation script:
```bash
~/PROJECTS/navelect-kicad-template/scripts/new_project.sh <ProjectName> "$(pwd)"
```
*Example:* `~/PROJECTS/navelect-kicad-template/scripts/new_project.sh 4-switch_buck_boost "$(pwd)"`

### Step 2: Add Components
Open the `components.txt` file inside your new project folder. Paste the LCSC part numbers you need, **one per line**. 

**Component List Format:**
```text
C2040
C14663
C381039
```

### Step 3: Run the Import Script
In your terminal, navigate to your new project folder and run the Python script:
```bash
cd <YourProjectName>
python ~/PROJECTS/navelect-kicad-template/scripts/import_lcsc.py
```
*Note: The script will read `components.txt`, download the parts into the `libs/` folder, and format them so KiCad can read them instantly.*

### Step 4: Open in KiCad
Open your `.kicad_pro` file. The symbols and footprints will be automatically available in the `Navelect_Board` library. You can place them using the `A` (Add Symbol) or `O` (Add Footprint) hotkeys.

---

## 🤖 AI Assistant Prompt
*(Copy and paste everything below this line when starting a new chat with an LLM to get the correct workflow)*

> **Context for the AI:**
> I am using a custom KiCad workflow called "Navelect". I have an automation script that fetches parts from LCSC. When I ask you for components for a design:
> 
> 1. **Never** tell me to download symbols manually from SnapEDA or the manufacturer website.
> 2. **Always** provide the exact **LCSC Part Number** (e.g., `C2040`) for every component.
> 3. Provide the component list in a plain text block where each LCSC part number is on a new line so I can copy-paste it directly into my `components.txt` file.
> 4. Provide the terminal command `python scripts/import_lcsc.py` at the end of the component list so I remember to run it.
> 5. If a component doesn't have an LCSC part number, suggest a direct JLCPCB/LCSC alternative.
> 
> **Example format for your response:**
> Here are the parts for the Buck-Boost converter power stage. Paste these into your `components.txt`:
> ```text
> C14663
> C2040
> C381039
> ```
> Then run:
> `python scripts/import_lcsc.py`

---
*Created by Naveen Kumar (Navelect).*
