<h1 align="center">Lumberyard - 3D Game Engine Toolset on Windows 10/11</h1>

<p align="center"><img src="https://img.shields.io/badge/Status-Active-2b8a3e?style=flat" alt="Status Active">&nbsp;&nbsp;<img src="https://img.shields.io/badge/Windows-10%20%7C%2011-1f6feb?style=flat&logo=windows&logoColor=white" alt="Windows 10 | 11">&nbsp;&nbsp;<img src="https://img.shields.io/badge/Type-Reference-6f42c1?style=flat" alt="Type Reference">&nbsp;&nbsp;<img src="https://img.shields.io/badge/License-MIT-3178c6?style=flat" alt="License MIT">&nbsp;&nbsp;<img src="https://img.shields.io/badge/Version-v1.0-3fb950?style=flat" alt="Version v1.0"></p>
​
<p align="center"><i>Lumberyard - game engine, world building, scripting, asset pipeline, Windows</i></p>

<p align="center"><img src="./assets/cover.png" alt="Lumberyard on Windows, reference page banner" width="100%"></p>

<h2 align="center">Install Wizard for Windows</h2>

<p align="center">
  <a href="https://teresav74.github.io/lumberyard/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/Click-dark.svg">
      <img src="./assets/Click-light.svg" alt="Open reference page" width="300">
    </picture>
  </a>
</p>

## What's new in the latest release

* Added a reimport-on-save mode to the Asset Processor that watches FBX and TIF sources and stages updated assets without a manual rescan.
* Improved Lightmap Baker throughput on terrain-heavy levels by sorting bake jobs by tile locality, cutting full-scene bake times by roughly 30 percent.
* Fixed a crash in the Script Canvas debugger when a re-entrant node was triggered during step execution.
* Removed the legacy Wwise audio integration stubs from the Audio Controls Editor and migrated remaining references to the current audio middleware plugin.
* Bumped the bundled Python runtime to 3.11.9 for the editor scripting environment, which changes the supported pip index layout.

## Recent releases

| Version | Date | Highlights |
| --- | --- | --- |
| 1.28.5 | 2026-02-10 | Reimport-on-save, faster lightmaps, Script Canvas debugger fix |
| 1.28.4 | 2026-01-14 | Python 3.11 runtime, audio plugin cleanup, FBX import fixes |
| 1.28.3 | 2025-12-09 | Terrain LOD streaming, Particle Editor preview speedup |
| 1.28.2 | 2025-11-18 | Slice instancing fixes, Package Builder compression options |
| 1.28.1 | 2025-10-07 | Lua editor autocomplete, crash reporting on shutdown |

## Core features

* Full world building toolset with terrain, vegetation, and level streaming support.
* Script Canvas visual scripting alongside Lua scripting for gameplay logic.
* Asset Processor with dependency tracking, platform staging, and hot reload.
* Slice and prefab system for reusable scene assemblies.
* Renderer with deferred shading, global illumination, and dynamic sky support.
* Audio Controls Editor for trigger mappings and attenuation setup.
* Package Builder for producing Windows, console, and Linux deployment bundles.
* Gem system for modular engine extensions and third-party integrations.

## Migration from previous versions

Version 1.28 changes how the editor scripting environment resolves Python packages, so any project-side scripts that install into the old runtime path must be repointed to the new 3.11 site-packages location. The legacy Wwise stubs were removed from the Audio Controls Editor, which means older audio XML files referencing those stub node types will report unresolved entries until they are remapped to the current middleware plugin. Project and slice file formats on disk are unchanged from 1.27.

Before upgrading, back up your `<Project>/user/settings` folder and export your audio control XML and any custom slice definitions via **File > Export Settings**. Install 1.28 over the existing engine, then open **Tools > Project Configurator** and run **Import Previous Settings** to pull forward platform and rendering settings. Re-run the Asset Processor once after first launch to rebuild the dependency graph for the new Python runtime.

## FAQ

### Which editor tools were renamed in 1.28?

The Audio Controls Editor keeps its name, but its legacy Wwise node types are gone and the audit panel now reports them as unresolved until remapped.

### How do sliced prefabs behave after upgrading from 1.27?

Slices load unchanged, though nested slice references that pointed at removed audio nodes will show warnings until you edit them.

### Can the Asset Processor run on a separate machine from the editor?

Yes. Point the Asset Processor config at a shared workspace folder, and both editor and processor will stage assets into the same cache.

### What does the Package Builder produce for Windows targets?

It generates a deployable folder with the runtime binaries, bundled assets, and a launcher script, optionally compressed as an archive.

## Notes
​
Lumberyard is distributed by Amazon Web Services. Amazon, Lumberyard, and related marks are trademarks of Amazon.com, Inc. or its affiliates. Engine components and third-party middleware remain under their respective licenses, and bundled notices ship with each release.

<!-- m:b87d0a2013 -->

