import fs from "node:fs/promises";
import path from "node:path";
import { pathToFileURL } from "node:url";
import { FileBlob, PresentationFile } from "@oai/artifact-tool";

const WORKSPACE = "E:/留学/西浦/ISA407 Natural Language/project/paper_tutor";
const BUILD_DIR = path.join(WORKSPACE, "presentation", "build");
const OUTPUT_DIR = path.join(WORKSPACE, "presentation", "output");
const FINAL_PREVIEW_DIR = path.join(BUILD_DIR, "final_previews");
const STAGING_DIR = path.join(WORKSPACE, ".codex-finalizer");
const CANDIDATE = path.join(BUILD_DIR, "ISA407_Group_Project_Slides_draft.pptx");
const FINAL_PPTX = path.join(OUTPUT_DIR, "ISA407_Group_Project_Slides_final.pptx");
const SKILL_DIR =
  "C:/Users/13838/.codex/plugins/cache/openai-primary-runtime/presentations/26.1205.10035/skills/presentations";
const RUNTIME_NODE_MODULES =
  "C:/Users/13838/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules";
const RUNTIME_PYTHON =
  "C:/Users/13838/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe";

process.env.RUNTIME_NODE_MODULES = RUNTIME_NODE_MODULES;
process.env.CODEX_PRIMARY_RUNTIME_NODE_MODULES = RUNTIME_NODE_MODULES;

const { finalizePresentation } = await import(
  pathToFileURL(path.join(SKILL_DIR, "container_tools/artifact_tool_utils.mjs")).href
);

await fs.mkdir(OUTPUT_DIR, { recursive: true });
await fs.mkdir(STAGING_DIR, { recursive: true });
await fs.mkdir(FINAL_PREVIEW_DIR, { recursive: true });

const requirements = {
  explicitTotalSlideCount: 11,
  requiredNativeChartOwnerSlides: [6, 7, 8, 9],
  layoutArgs: ["--cover-role", "cover"],
};

const result = await finalizePresentation({
  ...requirements,
  workspaceDir: WORKSPACE,
  candidatePath: CANDIDATE,
  finalPath: FINAL_PPTX,
  pythonExecutable: RUNTIME_PYTHON,
  integrityValidatorPath: path.join(
    SKILL_DIR,
    "container_tools/inspect_presentation_package_integrity.py",
  ),
  layoutValidatorPath: path.join(
    SKILL_DIR,
    "container_tools/inspect_presentation_layout_geometry.py",
  ),
  layoutArgs: [
    "--expected-slide-size-emu",
    "12192000,6858000",
    "--validate-bullet-geometry",
    ...(requirements.layoutArgs ?? []),
  ],
  requiredNativeTableOwnerSlides: [],
  materializeLiteralChartWorkbooks: true,
  chartSources: {
    "ppt/slides/charts/chart1.xml":
      "data/system_runs/test_comparison_evidencefix.json, systems[].success_rate; n=30 locked-test questions.",
    "ppt/slides/charts/chart2.xml":
      "data/system_runs/test_comparison_evidencefix.json, systems[].mean_answer_correctness, mean_citation_support and unsupported_claim_rate.",
    "ppt/slides/charts/chart3.xml":
      "data/system_runs/test_comparison_evidencefix.json, systems[s1,s2,s3].by_question_type.success_rate.",
    "ppt/slides/charts/chart4.xml":
      "data/system_runs/test_comparison_evidencefix.json, matched-tone analysis for systems[s1,s2,s3]; five pairs.",
  },
  fontPolicy: { basis: "design", families: ["Arial"] },
  verifyArtifactToolImport: true,
  receiptPath: path.join(
    STAGING_DIR,
    `${path.basename(FINAL_PPTX)}.validation.json`,
  ),
});

const finalPresentation = await PresentationFile.importPptx(
  await FileBlob.load(FINAL_PPTX),
);
for (const [index, renderedSlide] of finalPresentation.slides.items.entries()) {
  const stem = `slide-${String(index + 1).padStart(2, "0")}`;
  const png = await finalPresentation.export({
    slide: renderedSlide,
    format: "png",
    scale: 1,
  });
  await fs.writeFile(
    path.join(FINAL_PREVIEW_DIR, `${stem}.png`),
    new Uint8Array(await png.arrayBuffer()),
  );
}

console.log(JSON.stringify({ final: FINAL_PPTX, validation: result }, null, 2));
