# 📖 Documentation Index

Welcome! This index helps you find the right documentation for your needs.

## 🚀 Getting Started

**Start here if you want to use the viewer right away:**

1. **[QUICK_START.md](QUICK_START.md)** - Quick reference guide
   - One-command startup
   - Common tasks
   - Troubleshooting

## 📚 Complete Documentation

**Read these for detailed information:**

2. **[COMPLETE.md](COMPLETE.md)** - Project completion summary
   - What was created
   - Statistics
   - Success criteria

3. **[PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)** - Technical overview
   - How it works
   - Architecture
   - Development workflow

4. **[toolchanger_js_model_v2/README.md](toolchanger_js_model_v2/README.md)** - Viewer documentation
   - Features
   - File structure
   - Development guide

5. **[toolchanger_js_model_v2/TRANSFORMATIONS.md](toolchanger_js_model_v2/TRANSFORMATIONS.md)** - Transformation system
   - How transformations work
   - Examples
   - Debugging guide

## 🎯 Quick Links by Task

### I want to...

**View the 3D model in my browser**
→ Run `./start_viewer.sh` then open http://localhost:5173

**Update the viewer after changing OpenSCAD**
→ Run `./update_viewer.sh` then `./start_viewer.sh`

**Move a model to a different position**
→ See [TRANSFORMATIONS.md](toolchanger_js_model_v2/TRANSFORMATIONS.md) - "Modifying Positions"

**Understand how transformations work**
→ See [TRANSFORMATIONS.md](toolchanger_js_model_v2/TRANSFORMATIONS.md) - "Basic Transformations"

**Learn about the project structure**
→ See [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) - "Directory Structure"

**Troubleshoot an issue**
→ See [QUICK_START.md](QUICK_START.md) - "Troubleshooting"

**Develop new features**
→ See [toolchanger_js_model_v2/README.md](toolchanger_js_model_v2/README.md) - "Development"

## 🛠️ Scripts Reference

| Script | Purpose | Documentation |
|--------|---------|---------------|
| `start_viewer.sh` | Start the viewer | [QUICK_START.md](QUICK_START.md) |
| `update_viewer.sh` | Update after OpenSCAD changes | [QUICK_START.md](QUICK_START.md) |
| `extract_models.py` | Extract transformations | [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) |
| `setup_viewer.py` | Copy STLs and config | [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) |

## 📊 Key Information

- **377 models** extracted from OpenSCAD
- **724 STL files** copied
- **25 categories** organized
- **100% automatic** extraction

## 🎓 Learning Path

### Beginner
1. Read [QUICK_START.md](QUICK_START.md)
2. Run `./start_viewer.sh`
3. Explore the viewer

### Intermediate
1. Read [COMPLETE.md](COMPLETE.md)
2. Read [toolchanger_js_model_v2/README.md](toolchanger_js_model_v2/README.md)
3. Try modifying a model position

### Advanced
1. Read [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)
2. Read [TRANSFORMATIONS.md](toolchanger_js_model_v2/TRANSFORMATIONS.md)
3. Understand the extraction process
4. Develop custom features

## 📁 File Locations

```
rister-toolchanger-4dispenser/
├── QUICK_START.md              ← Start here!
├── COMPLETE.md                 ← Project summary
├── PROJECT_SUMMARY.md          ← Technical details
├── INDEX.md                    ← This file
│
├── start_viewer.sh             ← Run this to start
├── update_viewer.sh            ← Run this to update
├── extract_models.py           ← Extraction script
├── setup_viewer.py             ← Setup script
│
└── toolchanger_js_model_v2/
    ├── README.md               ← Viewer docs
    ├── TRANSFORMATIONS.md      ← Transform guide
    └── src/App.tsx             ← Main viewer code
```

## 🔍 Search by Topic

### Transformations
- [TRANSFORMATIONS.md](toolchanger_js_model_v2/TRANSFORMATIONS.md) - Complete guide
- [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) - "How It Works"

### OpenSCAD Integration
- [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) - "Extraction Process"
- [TRANSFORMATIONS.md](toolchanger_js_model_v2/TRANSFORMATIONS.md) - "Modifying Positions"

### Viewer Features
- [toolchanger_js_model_v2/README.md](toolchanger_js_model_v2/README.md) - "Features"
- [QUICK_START.md](QUICK_START.md) - "Key Features"

### Development
- [toolchanger_js_model_v2/README.md](toolchanger_js_model_v2/README.md) - "Development"
- [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) - "Technical Details"

### Troubleshooting
- [QUICK_START.md](QUICK_START.md) - "Troubleshooting"
- [COMPLETE.md](COMPLETE.md) - "Troubleshooting"

## 💡 Tips

- **First time?** Start with [QUICK_START.md](QUICK_START.md)
- **Need details?** Check [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)
- **Having issues?** See troubleshooting sections
- **Want to develop?** Read the viewer [README.md](toolchanger_js_model_v2/README.md)

## 📞 Quick Help

**Viewer won't start?**
```bash
cd toolchanger_js_model_v2
rm -rf node_modules
npm install
npm run dev
```

**Models in wrong position?**
```bash
./update_viewer.sh
```

**Need to understand transformations?**
→ Read [TRANSFORMATIONS.md](toolchanger_js_model_v2/TRANSFORMATIONS.md)

## ✨ What's Next?

1. Run `./start_viewer.sh`
2. Explore your 3D assembly
3. Make changes to OpenSCAD if needed
4. Run `./update_viewer.sh` to see changes

---

**Ready to start?** Run `./start_viewer.sh` and open http://localhost:5173

*Last updated: 2025-02-23*
