# ⚡ Navelect KiCad Template

A professional, automated KiCad project template optimized for JLCPCB/LCSC component sourcing. This template eliminates the manual friction of creating new projects, searching for symbols, and linking footprints. It is specifically designed for rapid prototyping of Power Electronics, Microcontroller, and Dev boards.

## 🚀 Features
* **Pre-linked Libraries:** The `sym-lib-table` and `fp-lib-table` are pre-configured with relative paths (`${KIPRJMOD}`), making the template fully portable.
* **Automated Project Generation:** A bash script clones the template, renames the project files, and sets up the directory structure instantly.
* **LCSC/EasyEDA Automation:** A Python script reads a list of LCSC part numbers and automatically downloads the symbols, footprints, and 3D models directly into the project's `libs/` folder using `easyeda2kicad`.
* **Paced Import (`slow_import.py`):** Wrapper around `import_lcsc.py` that imports one part at a time, pauses between parts, backs off on HTTP 403/429 blocks, and remembers what's already done in `.imported_parts`.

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
│   ├── import_lcsc.py         # Fetches parts from LCSC (batch, from components.txt)
│   ├── slow_import.py         # Paced import: one part at a time + 403/429 backoff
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

A generated project looks like this:
```text
<ProjectName>/
├── libs/                      # Navelect_Board.kicad_sym / .pretty / .3dshapes
├── scripts/                   # copied import_lcsc.py + slow_import.py
├── components.txt             # LCSC part numbers, one per line (MUST be at project root)
├── <ProjectName>.kicad_pro
├── <ProjectName>.kicad_sch
├── <ProjectName>.kicad_pcb
├── sym-lib-table
└── fp-lib-table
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
Open the `components.txt` file **in your new project's root folder**. Paste the LCSC part numbers you need, **one per line**.

> ⚠️ `components.txt` must sit in the project root next to `libs/`. If it ended up inside `scripts/`, move it up first:
> ```bash
> mv scripts/components.txt ./components.txt
> ```

**Component List Format:**
```text
C2040
C14663
C381039
```

### Step 3: Run the Import Script — FROM THE PROJECT ROOT
```bash
cd <YourProjectName>
python scripts/import_lcsc.py
```

For large lists (or if LCSC starts rate-limiting you), use the paced wrapper instead:
```bash
cd <YourProjectName>
python scripts/slow_import.py
```
`slow_import.py` imports one part at a time, waits between parts (`--delay`, default 15s), backs off on HTTP 403/429, records successes in `.imported_parts`, and restores `components.txt` when done. Useful flags:
```bash
python scripts/slow_import.py --start-at C36658   # resume from a part
python scripts/slow_import.py --delay 20          # slower pacing
```

### Step 4: Open in KiCad
Open your `.kicad_pro` file. The symbols and footprints will be automatically available in the `Navelect_Board` library. You can place them using the `A` (Add Symbol) or `O` (Add Footprint) hotkeys.

---

## ⚠️ IMPORTANT: Run scripts from the project root

The Python scripts use **relative paths** (`components.txt`, `libs/`). They resolve against the **current working directory**, not the script's location. So:

* ✅ Correct: `cd <ProjectName> && python scripts/import_lcsc.py`
* ❌ Wrong: `cd <ProjectName>/scripts && python import_lcsc.py`

If you run from inside `scripts/`, the script will look for `scripts/components.txt` and write footprints to a stray `scripts/libs/` folder instead of the project's `libs/`.

Symptoms you ran it from the wrong directory:
* `Error: components.txt not found.`
* A new `scripts/libs/` folder appears.
* `easyeda2kicad` succeeds but nothing shows up in your KiCad library.

Also note `.imported_parts` and `components.txt.bak` (used by `slow_import.py`) are created in the current working directory — another reason to always run from the project root.

### Known issue (fix planned)
The scripts should anchor their paths to their own location using `Path(__file__).resolve()` so they work from any directory. This is **not implemented yet** in this version; until then, always run from the project root as shown above. A fixed version will anchor `components.txt`, `libs/`, and `.imported_parts` automatically. (TODO: update `import_lcsc.py` + `slow_import.py` and remove this note.)

---

## 🤖 AI Assistant Prompt
*(Copy and paste everything below this line when starting a new chat with an LLM to get the correct workflow)*

> **Context for the AI:**
> I am using a custom KiCad workflow called "Navelect". I have an automation script that fetches parts from LCSC. When I ask you for components for a design:
> 
> 1. **Never** tell me to download symbols manually from SnapEDA or the manufacturer website.
> 2. **Always** provide the exact **LCSC Part Number** (e.g., `C2040`) for every component.
> 3. Provide the component list in a plain text block where each LCSC part number is on a new line so I can copy-paste it directly into my `components.txt` file (project root).
> 4. Provide the terminal commands to run from the **project root**: `python scripts/import_lcsc.py` (or `python scripts/slow_import.py` for large lists / rate limits) at the end of the component list so I remember to run it.
> 5. If a component doesn't have an LCSC part number, suggest a direct JLCPCB/LCSC alternative.
> 
> **Example format for your response:**
> Here are the parts for the Buck-Boost converter power stage. Paste these into your `components.txt` (in the project root):
> ```text
> C14663
> C2040
> C381039
> ```
> Then run (from the project root):
> ```bash
> python scripts/import_lcsc.py
> ```

---
*Created by Naveen Kumar (Navelect).*
