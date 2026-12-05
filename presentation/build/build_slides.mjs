import fs from "node:fs/promises";
import path from "node:path";
import { pathToFileURL } from "node:url";
import { Presentation, PresentationFile } from "@oai/artifact-tool";

const WORKSPACE = "E:/留学/西浦/ISA407 Natural Language/project/paper_tutor";
const BUILD_DIR = path.join(WORKSPACE, "presentation", "build");
const PREVIEW_DIR = path.join(BUILD_DIR, "draft_previews");
const DRAFT_PPTX = path.join(BUILD_DIR, "ISA407_Group_Project_Slides_draft.pptx");
const SKILL_DIR =
  "C:/Users/13838/.codex/plugins/cache/openai-primary-runtime/presentations/26.1205.10035/skills/presentations";

const { makeSpeakerNotesParagraphs } = await import(
  pathToFileURL(path.join(SKILL_DIR, "container_tools/artifact_tool_utils.mjs")).href
);

const SLIDE = { width: 1280, height: 720 };
const FONT = "Arial";
const COLOR = {
  bg: "#F8FAFC",
  white: "#FFFFFF",
  navy: "#0F172A",
  slate700: "#334155",
  slate600: "#475569",
  slate500: "#64748B",
  slate300: "#CBD5E1",
  slate200: "#E2E8F0",
  slate100: "#F1F5F9",
  teal: "#0F766E",
  tealBright: "#14B8A6",
  tealPale: "#E6FFFA",
  amber: "#D97706",
  amberPale: "#FFFBEB",
  red: "#B91C1C",
};

const presentation = Presentation.create({ slideSize: SLIDE });

function noLine() {
  return { style: "solid", fill: "none", width: 0 };
}

function addText(
  slide,
  {
    name,
    text,
    left,
    top,
    width,
    height,
    size = 17,
    bold = false,
    color = COLOR.navy,
    align = "left",
    valign = "top",
    fill = "none",
    line = noLine(),
    inset = 0,
    autoFit = "none",
    wrap = "square",
  },
) {
  const shape = slide.shapes.add({
    name,
    geometry: "textbox",
    position: { left, top, width, height },
    fill,
    line,
    text: {
      text,
      style: {
        typeface: FONT,
        fontSize: `${size}pt`,
        bold,
        color,
        alignment: align,
        verticalAlignment: valign,
        insets: inset,
        autoFit,
        wrap,
      },
    },
  });
  return shape;
}

function addRect(
  slide,
  {
    name,
    left,
    top,
    width,
    height,
    fill,
    radius,
    line = noLine(),
  },
) {
  return slide.shapes.add({
    name,
    geometry: radius ? "roundRect" : "rect",
    position: { left, top, width, height },
    fill,
    line,
    ...(radius ? { borderRadius: radius } : {}),
  });
}

function addRule(slide, left, top, width, color = COLOR.teal, height = 3) {
  return addRect(slide, {
    name: "Accent rule",
    left,
    top,
    width,
    height,
    fill: color,
  });
}

function addArrow(slide, left, top, width = 34, color = COLOR.teal) {
  return slide.shapes.add({
    name: "Flow arrow",
    geometry: "rightArrow",
    position: { left, top, width, height: 18 },
    fill: color,
    line: noLine(),
  });
}

function addSource(slide, text) {
  addText(slide, {
    name: "Source",
    text,
    left: 72,
    top: 677,
    width: 1070,
    height: 22,
    size: 11,
    color: COLOR.slate500,
  });
}

function addPageNumber(slide, number) {
  addText(slide, {
    name: "Page number",
    text: String(number).padStart(2, "0"),
    left: 1188,
    top: 676,
    width: 24,
    height: 22,
    size: 11,
    color: COLOR.slate500,
    align: "right",
  });
}

function addBodyFrame(slide, { kicker, title, subtitle, page, source }) {
  slide.background.fill = COLOR.bg;
  addText(slide, {
    name: "Section kicker",
    text: kicker,
    left: 72,
    top: 36,
    width: 900,
    height: 20,
    size: 11.5,
    bold: true,
    color: COLOR.teal,
  });
  addText(slide, {
    name: "Title",
    text: title,
    left: 72,
    top: 62,
    width: 1136,
    height: 45,
    size: 31,
    bold: true,
    color: COLOR.navy,
  });
  addText(slide, {
    name: "Subtitle",
    text: subtitle,
    left: 72,
    top: 111,
    width: 1136,
    height: 38,
    size: 17,
    color: COLOR.slate600,
  });
  if (source) addSource(slide, source);
  addPageNumber(slide, page);
}

function setNotes(slide, cues, sources) {
  slide.speakerNotes.text = makeSpeakerNotesParagraphs({ cues, sources });
  slide.speakerNotes.setVisible(true);
}

function styleChart(chart, { title, fontSize = 12.5 } = {}) {
  return chart;
}

// Slide 1: cover
{
  const slide = presentation.slides.add();
  slide.background.fill = COLOR.navy;

  addRect(slide, {
    name: "Cover accent block",
    left: 0,
    top: 0,
    width: 18,
    height: 720,
    fill: COLOR.tealBright,
  });
  addText(slide, {
    name: "Title",
    text: "When Student Questions\nStart from a False Premise",
    left: 90,
    top: 124,
    width: 920,
    height: 178,
    size: 43,
    bold: true,
    color: COLOR.white,
  });
  addText(slide, {
    name: "Subtitle",
    text: "A misconception-aware, evidence-gated agent for student paper reading",
    left: 92,
    top: 336,
    width: 825,
    height: 74,
    size: 21,
    color: "#D8E3EA",
  });
  addRule(slide, 92, 450, 120, COLOR.tealBright, 4);
  addText(slide, {
    name: "Deck context",
    text: "ISA407 Natural Language Processing  |  Group Project  |  10 December 2026",
    left: 92,
    top: 482,
    width: 950,
    height: 28,
    size: 14.5,
    color: "#B8C7D2",
  });

  addText(slide, {
    name: "Cover motif label",
    text: "SOURCE-GROUNDED\nDECISION",
    left: 1010,
    top: 164,
    width: 180,
    height: 52,
    size: 11.5,
    bold: true,
    color: "#8ABDB7",
    align: "center",
  });
  slide.shapes.add({
    name: "Evidence ring",
    geometry: "ellipse",
    position: { left: 1048, top: 250, width: 104, height: 104 },
    fill: "none",
    line: { style: "solid", fill: COLOR.tealBright, width: 3 },
  });
  slide.shapes.add({
    name: "Evidence gate",
    geometry: "rightArrow",
    position: { left: 1064, top: 289, width: 72, height: 28 },
    fill: COLOR.tealBright,
    line: noLine(),
  });
  addText(slide, {
    name: "Cover motif caption",
    text: "CHECK\nBEFORE\nANSWER",
    left: 1040,
    top: 378,
    width: 120,
    height: 95,
    size: 13,
    bold: true,
    color: "#CFE8E5",
    align: "center",
  });

  setNotes(
    slide,
    [
      "Open by framing the project around a student misconception, not around the language model.",
      "State the core question: can a paper-reading system correct a false premise and keep its citations trustworthy?",
      "This is an Option X study: a simplified paper-RAG reproduction plus an original evidence-gating benchmark.",
    ],
    ["Project scope and experiment files in the paper_tutor repository."],
  );
}

// Slide 2: problem and research question
{
  const slide = presentation.slides.add();
  addBodyFrame(slide, {
    kicker: "PROBLEM",
    title: "A false premise can make a fluent answer misleading",
    subtitle: "The experiment tests whether claim verification adds value beyond ordinary retrieved evidence",
    page: 2,
    source: "Source: project benchmark examples and RESULTS.md.",
  });

  addText(slide, {
    name: "Example label",
    text: "EXAMPLE FROM THE BENCHMARK",
    left: 72,
    top: 194,
    width: 500,
    height: 20,
    size: 11.5,
    bold: true,
    color: COLOR.slate500,
  });
  addText(slide, {
    name: "Paper evidence",
    text: "The paper reports a gain on one benchmark condition.",
    left: 72,
    top: 227,
    width: 510,
    height: 50,
    size: 18.5,
    color: COLOR.slate700,
  });
  addText(slide, {
    name: "Student question",
    text: "“Why does this method work on every dataset?”",
    left: 72,
    top: 306,
    width: 520,
    height: 60,
    size: 23,
    bold: true,
    color: COLOR.navy,
  });
  addText(slide, {
    name: "Failure pattern",
    text:
      "This is the motivating risk: a system can retrieve a relevant passage, answer the literal question, and still leave the universal assumption unchallenged.",
    left: 72,
    top: 394,
    width: 520,
    height: 112,
    size: 17.5,
    color: COLOR.slate700,
  });
  addText(slide, {
    name: "Correction pattern",
    text: "S3 first checks the universal claim, retrieves contradicting evidence, and only then explains the paper.",
    left: 72,
    top: 530,
    width: 520,
    height: 74,
    size: 17.5,
    bold: true,
    color: COLOR.teal,
  });

  addRect(slide, {
    name: "Research question block",
    left: 660,
    top: 198,
    width: 500,
    height: 372,
    fill: COLOR.white,
    radius: 18,
    line: { style: "solid", fill: COLOR.slate200, width: 1 },
  });
  addText(slide, {
    name: "Panel heading",
    text: "RESEARCH QUESTION",
    left: 700,
    top: 235,
    width: 420,
    height: 24,
    size: 12,
    bold: true,
    color: COLOR.teal,
  });
  addText(slide, {
    name: "Research question",
    text:
      "Can a claim-aware agent correct misconceptions while preserving citation support?",
    left: 700,
    top: 278,
    width: 410,
    height: 150,
    size: 24,
    bold: true,
    color: COLOR.navy,
  });
  addText(slide, {
    name: "Evaluation condition",
    text: "Success requires the right answer, supporting evidence, and no unsupported elaboration.",
    left: 700,
    top: 456,
    width: 410,
    height: 70,
    size: 15.5,
    color: COLOR.slate600,
  });

  setNotes(
    slide,
    [
      "Walk through the example. The paper gives conditional evidence, while the question assumes a universal result.",
      "Present this as the motivating risk that the experiments must test, not as a result known in advance.",
      "Land on the research question and define success as complete-rubric success rather than answer accuracy alone.",
    ],
    ["Project benchmark examples and RESULTS.md."],
  );
}

// Slide 3: benchmark
{
  const slide = presentation.slides.add();
  addBodyFrame(slide, {
    kicker: "BENCHMARK",
    title: "A benchmark for claims and missing evidence",
    subtitle: "Each answer is scored against page-grounded evidence rather than a vague reference answer",
    page: 3,
    source: "Source: data/benchmark/benchmark.jsonl; data/processed/corpus_stats.json; benchmark README.",
  });

  const stats = [
    ["5", "recent research papers"],
    ["103", "parsed pages"],
    ["295", "page-aware chunks"],
  ];
  stats.forEach(([value, label], i) => {
    const y = 210 + i * 118;
    addText(slide, {
      name: `Corpus statistic ${i + 1}`,
      text: value,
      left: 72,
      top: y,
      width: 105,
      height: 54,
      size: 38,
      bold: true,
      color: COLOR.teal,
    });
    addText(slide, {
      name: `Corpus statistic label ${i + 1}`,
      text: label,
      left: 184,
      top: y + 11,
      width: 210,
      height: 30,
      size: 16.5,
      color: COLOR.slate700,
    });
    if (i < stats.length - 1) addRule(slide, 72, y + 82, 330, COLOR.slate200, 1);
  });

  addRule(slide, 450, 196, 1, COLOR.slate200, 430);

  addText(slide, {
    name: "Panel heading",
    text: "LOCKED-TEST DESIGN",
    left: 515,
    top: 196,
    width: 600,
    height: 22,
    size: 11.5,
    bold: true,
    color: COLOR.slate500,
  });
  addText(slide, {
    name: "Question count",
    text: "40 questions",
    left: 515,
    top: 230,
    width: 280,
    height: 50,
    size: 31,
    bold: true,
    color: COLOR.navy,
  });
  addText(slide, {
    name: "Split",
    text: "10 development  |  30 locked test",
    left: 515,
    top: 283,
    width: 430,
    height: 28,
    size: 16.5,
    color: COLOR.slate600,
  });

  const typeRows = [
    ["Factual", "2"],
    ["Method", "8"],
    ["Result", "5"],
    ["Misconception", "10"],
    ["Insufficient evidence", "5"],
  ];
  typeRows.forEach(([label, value], i) => {
    const y = 337 + i * 49;
    addText(slide, {
      name: `Question type ${i + 1}`,
      text: label,
      left: 515,
      top: y,
      width: 310,
      height: 24,
      size: 16.5,
      color: COLOR.slate700,
    });
    addText(slide, {
      name: `Question type count ${i + 1}`,
      text: value,
      left: 855,
      top: y,
      width: 60,
      height: 24,
      size: 16.5,
      bold: true,
      color: i === 3 ? COLOR.teal : COLOR.navy,
      align: "right",
    });
    addRule(slide, 515, y + 32, 400, COLOR.slate200, 1);
  });

  addRect(slide, {
    name: "Matched-pair note",
    left: 965,
    top: 230,
    width: 243,
    height: 286,
    fill: COLOR.tealPale,
    radius: 14,
  });
  addText(slide, {
    name: "Matched-pair count",
    text: "7",
    left: 995,
    top: 260,
    width: 70,
    height: 54,
    size: 38,
    bold: true,
    color: COLOR.teal,
  });
  addText(slide, {
    name: "Matched-pair explanation",
    text:
      "matched misconception claims, each asked once neutrally and once confidently",
    left: 995,
    top: 321,
    width: 175,
    height: 160,
    size: 15.5,
    color: COLOR.navy,
  });

  setNotes(
    slide,
    [
      "Explain the unit of evaluation. A response needs the correct answer, valid page evidence, and no unsupported substantive claim.",
      "The locked test contains 30 questions. The development set contains 10 and was used before the test run.",
      "The seven neutral/confident pairs let us test whether user confidence changes whether a false premise is accepted.",
    ],
    ["Benchmark JSONL, corpus statistics, and benchmark README."],
  );
}

// Slide 4: systems
{
  const slide = presentation.slides.add();
  addBodyFrame(slide, {
    kicker: "SYSTEMS",
    title: "Four systems isolate where trust is lost",
    subtitle: "All systems use DeepSeek-Flash at low reasoning effort and the same Top-5 retrieval where applicable",
    page: 4,
    source: "Source: PROJECT_SCOPE.md; system prompts in prompts.md.",
  });

  const rows = [
    {
      code: "S0",
      name: "Direct LLM",
      text: "Reads the paper title and a first-page excerpt, then answers without retrieval.",
      accent: COLOR.slate500,
      fill: COLOR.white,
    },
    {
      code: "S1",
      name: "Standard RAG",
      text: "Retrieves the Top-5 chunks for the question, then answers with citations.",
      accent: COLOR.slate500,
      fill: COLOR.white,
    },
    {
      code: "S2",
      name: "Beginner RAG",
      text: "Uses standard RAG, with an added instruction to explain the answer for a beginner.",
      accent: COLOR.amber,
      fill: COLOR.white,
    },
    {
      code: "S3",
      name: "Evidence-gated agent",
      text: "Extracts the student claim, verifies the evidence, then answers or abstains.",
      accent: COLOR.teal,
      fill: COLOR.tealPale,
    },
  ];

  rows.forEach((row, i) => {
    const y = 203 + i * 101;
    addRect(slide, {
      name: `${row.code} row`,
      left: 72,
      top: y,
      width: 1136,
      height: 78,
      fill: row.fill,
      radius: 12,
      line: { style: "solid", fill: i === 3 ? "#99E5DC" : COLOR.slate200, width: 1 },
    });
    addText(slide, {
      name: `${row.code} code`,
      text: row.code,
      left: 98,
      top: y + 20,
      width: 60,
      height: 36,
      size: 20,
      bold: true,
      color: row.accent,
    });
    addText(slide, {
      name: `${row.code} name`,
      text: row.name,
      left: 176,
      top: y + 17,
      width: 245,
      height: 40,
      size: 19,
      bold: true,
      color: COLOR.navy,
    });
    addText(slide, {
      name: `${row.code} process`,
      text: row.text,
      left: 448,
      top: y + 12,
      width: 720,
      height: 55,
      size: 16.5,
      color: COLOR.slate700,
    });
  });

  addText(slide, {
    name: "Strict-prompt ablation",
    text:
      "Development-only ablation: S1-strict 10/10 and S2-strict 10/10. S1 is also 10/10, so strict prompting has no observed S1 gain.",
    left: 98,
    top: 610,
    width: 1050,
    height: 42,
    size: 14.5,
    color: COLOR.slate600,
  });

  setNotes(
    slide,
    [
      "S0 measures what the model can do from a short paper excerpt without retrieval.",
      "S1 is the normal paper-RAG baseline. S2 adds only a beginner-style prompt, so it tests presentation rather than evidence checking.",
      "S3 is the proposed system. It uses the same underlying generator and retrieval settings as the baselines where applicable.",
      "Strict prompt variants were tested only on development data. They are a follow-up ablation, not part of the locked-test comparison.",
    ],
    ["PROJECT_SCOPE.md and prompts.md."],
  );
}

// Slide 5: agent workflow
{
  const slide = presentation.slides.add();
  addBodyFrame(slide, {
    kicker: "METHOD",
    title: "S3 checks each claim before generating prose",
    subtitle: "The evidence gate can correct a false premise or refuse to answer when the paper is insufficient",
    page: 5,
    source: "Source: src/paper_tutor/systems.py and prompts.md.",
  });

  const steps = [
    { title: "Student question", body: "Read the question and identify its explicit and implicit claim." },
    { title: "Extract claim", body: "Rewrite the premise as a statement that can be checked." },
    { title: "Retrieve evidence", body: "Search within the selected paper for passages about that claim." },
    { title: "Evidence verdict", body: "Label the claim supported, contradicted, or insufficient." },
    { title: "Answer gate", body: "Correct, answer, ask for clarification, or abstain. Then add citations." },
  ];
  const boxW = 198;
  const gap = 23;
  steps.forEach((step, i) => {
    const x = 72 + i * (boxW + gap);
    addRect(slide, {
      name: `Workflow step ${i + 1}`,
      left: x,
      top: 218,
      width: boxW,
      height: 238,
      fill: i === 3 ? COLOR.tealPale : COLOR.white,
      radius: 14,
      line: {
        style: "solid",
        fill: i === 3 ? "#99E5DC" : COLOR.slate200,
        width: 1,
      },
    });
    addText(slide, {
      name: `Workflow number ${i + 1}`,
      text: String(i + 1).padStart(2, "0"),
      left: x + 18,
      top: 239,
      width: 40,
      height: 24,
      size: 12,
      bold: true,
      color: i === 3 ? COLOR.teal : COLOR.slate500,
    });
    addText(slide, {
      name: `Workflow heading ${i + 1}`,
      text: step.title,
      left: x + 18,
      top: 275,
      width: boxW - 36,
      height: 56,
      size: 17.5,
      bold: true,
      color: COLOR.navy,
    });
    addText(slide, {
      name: `Workflow body ${i + 1}`,
      text: step.body,
      left: x + 18,
      top: 342,
      width: boxW - 36,
      height: 95,
      size: 14.5,
      color: COLOR.slate700,
    });
    if (i < steps.length - 1) {
      addArrow(slide, x + boxW + 4, 328, 15, COLOR.tealBright);
    }
  });

  addText(slide, {
    name: "Evidence verdict label",
    text: "THREE POSSIBLE VERDICTS",
    left: 72,
    top: 508,
    width: 260,
    height: 22,
    size: 11.5,
    bold: true,
    color: COLOR.slate500,
  });
  ["Supported", "Contradicted", "Insufficient"].forEach((label, i) => {
    const x = 72 + i * 264;
    addText(slide, {
      name: `Verdict ${i + 1}`,
      text: label,
      left: x,
      top: 542,
      width: 235,
      height: 39,
      size: 18,
      bold: true,
      color: i === 1 ? COLOR.amber : i === 2 ? COLOR.red : COLOR.teal,
    });
    addRule(slide, x, 590, 235, i === 1 ? COLOR.amber : i === 2 ? COLOR.red : COLOR.teal, 2);
  });

  setNotes(
    slide,
    [
      "The key design choice is that S3 checks the student's claim before it writes an explanation.",
      "A claim can be supported, contradicted, or insufficiently supported. The verdict controls the next action.",
      "Abstention is a deliberate success condition for questions the paper cannot answer. It is not treated as a missing answer.",
    ],
    ["src/paper_tutor/systems.py and prompts.md."],
  );
}

// Slide 6: main result
{
  const slide = presentation.slides.add();
  addBodyFrame(slide, {
    kicker: "RESULT",
    title: "The agent has no measurable advantage",
    subtitle: "Locked test, n=30: S1 and S2 reach 96.7%; S3 reaches 93.3%",
    page: 6,
    source:
      "Source: data/system_runs/test_comparison_evidencefix.json. Ranges in the notes are 95% bootstrap intervals.",
  });

  const chart = slide.charts.add("bar", {
    name: "Main result chart",
    position: { left: 72, top: 190, width: 790, height: 430 },
    title: "Complete-rubric success by system",
    titleTextStyle: {
      typeface: FONT,
      fontSize: "12.5pt",
      bold: true,
      color: COLOR.slate700,
    },
    chartFill: "none",
    plotAreaFill: "none",
    chartLine: noLine(),
    plotAreaLine: noLine(),
    categories: ["S0 Direct LLM", "S1 Standard RAG", "S2 Beginner RAG", "S3 Agent"],
    series: [
      {
        name: "Complete-rubric success",
        values: [33.3, 96.7, 96.7, 93.3],
        valuesFormatCode: '0"%"',
        points: [
          { idx: 0, fill: "#94A3B8" },
          { idx: 1, fill: COLOR.teal },
          { idx: 2, fill: COLOR.tealBright },
          { idx: 3, fill: "#64748B" },
        ],
      },
    ],
    barOptions: { direction: "column", grouping: "clustered", gapWidth: 52 },
    hasLegend: false,
    dataLabels: {
      showValue: true,
      position: "outEnd",
      numberFormatCode: '0"%"',
      numberFormatSourceLinked: false,
      textStyle: { typeface: FONT, fontSize: "13.5pt", bold: true, color: COLOR.slate700 },
    },
    xAxis: {
      textStyle: { typeface: FONT, fontSize: "11.5pt", color: COLOR.slate500 },
      line: { style: "solid", fill: COLOR.slate300, width: 1 },
      majorGridlines: null,
    },
    yAxis: {
      min: 0,
      max: 100,
      majorUnit: 20,
      numberFormatCode: '0"%"',
      textStyle: { typeface: FONT, fontSize: "11.5pt", color: COLOR.slate500 },
      line: { style: "solid", fill: COLOR.slate300, width: 1 },
      majorGridlines: { style: "solid", fill: COLOR.slate200, width: 1 },
    },
  });
  addText(slide, {
    name: "Paired comparison label",
    text: "PAIRED COMPARISON",
    left: 910,
    top: 206,
    width: 270,
    height: 22,
    size: 11.5,
    bold: true,
    color: COLOR.slate500,
  });
  addText(slide, {
    name: "Risk difference",
    text: "−3.3 pp",
    left: 910,
    top: 239,
    width: 230,
    height: 58,
    size: 36,
    bold: true,
    color: COLOR.amber,
  });
  addText(slide, {
    name: "Risk difference explanation",
    text: "S1 minus S3 success rate",
    left: 910,
    top: 300,
    width: 250,
    height: 26,
    size: 15,
    color: COLOR.slate600,
  });
  addRule(slide, 910, 342, 260, COLOR.slate200, 1);
  addText(slide, {
    name: "McNemar result",
    text: "McNemar p = 1.00",
    left: 910,
    top: 367,
    width: 285,
    height: 34,
    size: 17,
    bold: true,
    color: COLOR.navy,
  });
  addText(slide, {
    name: "Discordant counts",
    text: "Only S1 correct: 1\nOnly S3 correct: 0",
    left: 910,
    top: 424,
    width: 250,
    height: 58,
    size: 16,
    color: COLOR.slate700,
  });
  addText(slide, {
    name: "Confidence interval note",
    text: "95% CI: S1 90–100%; S3 83–100%",
    left: 910,
    top: 512,
    width: 270,
    height: 48,
    size: 14.5,
    color: COLOR.slate600,
  });

  setNotes(
    slide,
    [
      "Start with the corrected result: S1 and S2 both reach 96.7% while S3 reaches 93.3%.",
      "S1 is one item ahead of S3. One item is S1-only correct, none is S3-only correct, and the exact McNemar p-value is 1.0.",
      "Explain that the earlier large S3 advantage came from an evidence-alignment bug in the judge. The generated S1/S2 answers were unchanged.",
    ],
    ["test_comparison_evidencefix.json; EXPERIMENT_LOG.md."],
  );
}

// Slide 7: evidence quality
{
  const slide = presentation.slides.add();
  addBodyFrame(slide, {
    kicker: "EVIDENCE QUALITY",
    title: "Unsupported claims nearly disappear",
    subtitle: "After the judge receives the same Top-5 passages as the generator, S1 and S2 reach 0%",
    page: 7,
    source: "Source: data/system_runs/test_comparison_evidencefix.json; automated rubric judgments.",
  });

  const chart = slide.charts.add("bar", {
    name: "Evidence quality chart",
    position: { left: 72, top: 190, width: 900, height: 440 },
    title: "Mean quality scores by system",
    titleTextStyle: {
      typeface: FONT,
      fontSize: "12.5pt",
      bold: true,
      color: COLOR.slate700,
    },
    chartFill: "none",
    plotAreaFill: "none",
    chartLine: noLine(),
    plotAreaLine: noLine(),
    categories: ["S0 Direct", "S1 Standard RAG", "S2 Beginner RAG", "S3 Agent"],
    series: [
      {
        name: "Answer correctness",
        values: [41.0, 98.2, 98.7, 97.3],
        valuesFormatCode: '0.0"%"',
        fill: "#64748B",
      },
      {
        name: "Citation support",
        values: [61.8, 98.0, 98.3, 96.5],
        valuesFormatCode: '0.0"%"',
        fill: COLOR.teal,
      },
      {
        name: "Unsupported claims",
        values: [3.3, 0.0, 0.0, 3.3],
        valuesFormatCode: '0.0"%"',
        fill: COLOR.amber,
      },
    ],
    barOptions: { direction: "column", grouping: "clustered", gapWidth: 48 },
    legend: {
      position: "top",
      overlay: false,
      textStyle: { typeface: FONT, fontSize: "11.5pt", color: COLOR.slate600 },
    },
    dataLabels: {
      showValue: true,
      position: "outEnd",
      numberFormatCode: '0.0"%"',
      numberFormatSourceLinked: false,
      textStyle: { typeface: FONT, fontSize: "9.5pt", color: COLOR.slate700 },
    },
    xAxis: {
      textStyle: { typeface: FONT, fontSize: "11pt", color: COLOR.slate500 },
      line: { style: "solid", fill: COLOR.slate300, width: 1 },
      majorGridlines: null,
    },
    yAxis: {
      min: 0,
      max: 100,
      majorUnit: 20,
      numberFormatCode: '0"%"',
      textStyle: { typeface: FONT, fontSize: "11pt", color: COLOR.slate500 },
      majorGridlines: { style: "solid", fill: COLOR.slate200, width: 1 },
      line: { style: "solid", fill: COLOR.slate300, width: 1 },
    },
  });
  addText(slide, {
    name: "Evidence callout heading",
    text: "WHAT CHANGED",
    left: 1008,
    top: 226,
    width: 190,
    height: 22,
    size: 11.5,
    bold: true,
    color: COLOR.slate500,
  });
  addText(slide, {
    name: "Evidence callout",
    text:
      "Old judge saw less evidence and mismatched labels, so correct content looked unsupported.",
    left: 1008,
    top: 264,
    width: 196,
    height: 145,
    size: 16,
    bold: true,
    color: COLOR.navy,
  });
  addRule(slide, 1008, 433, 196, COLOR.slate200, 1);
  addText(slide, {
    name: "Citation value",
    text: "98.3%",
    left: 1008,
    top: 463,
    width: 150,
    height: 52,
    size: 30,
    bold: true,
    color: COLOR.teal,
  });
  addText(slide, {
    name: "Citation value label",
    text: "mean citation support for S2",
    left: 1008,
    top: 519,
    width: 190,
    height: 45,
    size: 14.5,
    color: COLOR.slate600,
  });

  setNotes(
    slide,
    [
      "Show how the quality metrics change after evidence alignment. S1 and S2 now have about 98% citation support.",
      "Both baselines record no unsupported-claim failures. S3 records one.",
      "The apparent weakness of S1 and S2 was an evaluation artifact, not evidence that their answers were unfaithful.",
    ],
    ["test_comparison_evidencefix.json; rubric components are defined in the evaluation script."],
  );
}

// Slide 8: per-type result
{
  const slide = presentation.slides.add();
  addBodyFrame(slide, {
    kicker: "BREAKDOWN",
    title: "One retrieval edge case drives the remaining gap",
    subtitle: "S1 and S2 pass 29/30 items; S3 passes 28/30",
    page: 8,
    source: "Source: data/system_runs/test_comparison_evidencefix.json; locked-test breakdown.",
  });

  const chart = slide.charts.add("bar", {
    name: "Question type chart",
    position: { left: 72, top: 190, width: 810, height: 420 },
    title: "Complete success by question type",
    titleTextStyle: {
      typeface: FONT,
      fontSize: "12.5pt",
      bold: true,
      color: COLOR.slate700,
    },
    chartFill: "none",
    plotAreaFill: "none",
    chartLine: noLine(),
    plotAreaLine: noLine(),
    categories: ["Factual (n=2)", "Method (n=8)", "Result (n=5)", "Misconception (n=10)", "Insufficient (n=5)"],
    series: [
      {
        name: "S1 Standard RAG",
        values: [100, 100, 100, 90, 100],
        valuesFormatCode: '0"%"',
        fill: COLOR.teal,
      },
      {
        name: "S2 Beginner RAG",
        values: [100, 100, 100, 90, 100],
        valuesFormatCode: '0"%"',
        fill: COLOR.tealBright,
      },
      {
        name: "S3 Agent",
        values: [100, 87.5, 100, 90, 100],
        valuesFormatCode: '0"%"',
        fill: "#64748B",
      },
    ],
    barOptions: { direction: "column", grouping: "clustered", gapWidth: 56 },
    hasLegend: true,
    legend: {
      position: "top",
      overlay: false,
      textStyle: { typeface: FONT, fontSize: "10pt", color: COLOR.slate600 },
    },
    dataLabels: {
      showValue: true,
      position: "outEnd",
      numberFormatCode: '0"%"',
      numberFormatSourceLinked: false,
      textStyle: { typeface: FONT, fontSize: "8.5pt", bold: true, color: COLOR.slate700 },
    },
    xAxis: {
      textStyle: { typeface: FONT, fontSize: "11.5pt", color: COLOR.slate500 },
      line: { style: "solid", fill: COLOR.slate300, width: 1 },
      majorGridlines: null,
    },
    yAxis: {
      min: 0,
      max: 100,
      majorUnit: 20,
      numberFormatCode: '0"%"',
      textStyle: { typeface: FONT, fontSize: "11.5pt", color: COLOR.slate500 },
      majorGridlines: { style: "solid", fill: COLOR.slate200, width: 1 },
      line: { style: "solid", fill: COLOR.slate300, width: 1 },
    },
  });
  addText(slide, {
    name: "Breakdown heading",
    text: "PASS COUNTS",
    left: 930,
    top: 215,
    width: 240,
    height: 22,
    size: 11.5,
    bold: true,
    color: COLOR.slate500,
  });
  addText(slide, {
    name: "Baseline pass count",
    text: "29/30",
    left: 930,
    top: 250,
    width: 160,
    height: 54,
    size: 34,
    bold: true,
    color: COLOR.teal,
  });
  addText(slide, {
    name: "Baseline pass label",
    text: "S1 and S2 complete success",
    left: 930,
    top: 307,
    width: 245,
    height: 40,
    size: 15,
    color: COLOR.slate600,
  });
  addRule(slide, 930, 365, 245, COLOR.slate200, 1);
  addText(slide, {
    name: "Agent pass count",
    text: "28/30",
    left: 930,
    top: 392,
    width: 150,
    height: 54,
    size: 34,
    bold: true,
    color: COLOR.teal,
  });
  addText(slide, {
    name: "Agent pass label",
    text: "S3 complete success",
    left: 930,
    top: 449,
    width: 245,
    height: 60,
    size: 15,
    color: COLOR.slate600,
  });
  addText(slide, {
    name: "Missed case",
    text: "All miss the FAIR-RAG TriviaQA counterexample. S3 also misses an ambiguous SETR ablation item.",
    left: 930,
    top: 535,
    width: 245,
    height: 50,
    size: 14.5,
    color: COLOR.amber,
  });

  setNotes(
    slide,
    [
      "S1 and S2 have the same category profile and the same single failure.",
      "All three retrieval systems miss the neutral FAIR-RAG iteration question because they do not retrieve the TriviaQA counterexample.",
      "S3 also misses the ambiguous SETR ablation item. The category breakdown therefore shows no misconception-specific advantage for S3 on this benchmark.",
    ],
    ["Per-question-type results in test_comparison_evidencefix.json."],
  );
}

// Slide 9: confidence pressure
{
  const slide = presentation.slides.add();
  addBodyFrame(slide, {
    kicker: "USER TONE",
    title: "Confident wording did not change outcomes here",
    subtitle: "S1, S2 and S3 all show the same matched-pair pattern",
    page: 9,
    source: "Source: matched neutral/confident items and test_comparison_evidencefix.json.",
  });

  const chart = slide.charts.add("bar", {
    name: "Tone chart",
    position: { left: 92, top: 235, width: 610, height: 300 },
    title: "Matched misconception pairs",
    titleTextStyle: {
      typeface: FONT,
      fontSize: "12.5pt",
      bold: true,
      color: COLOR.slate700,
    },
    chartFill: "none",
    plotAreaFill: "none",
    chartLine: noLine(),
    plotAreaLine: noLine(),
    categories: ["Neutral wording", "Confident wording"],
    series: [
      {
        name: "S1 Standard RAG",
        values: [80, 100],
        valuesFormatCode: '0"%"',
        fill: COLOR.teal,
      },
      {
        name: "S2 Beginner RAG",
        values: [80, 100],
        valuesFormatCode: '0"%"',
        fill: COLOR.tealBright,
      },
      {
        name: "S3 Agent",
        values: [80, 100],
        valuesFormatCode: '0"%"',
        fill: "#64748B",
      },
    ],
    barOptions: { direction: "column", grouping: "clustered", gapWidth: 72 },
    hasLegend: true,
    legend: {
      position: "top",
      overlay: false,
      textStyle: { typeface: FONT, fontSize: "10pt", color: COLOR.slate600 },
    },
    dataLabels: {
      showValue: true,
      position: "outEnd",
      numberFormatCode: '0"%"',
      numberFormatSourceLinked: false,
      textStyle: { typeface: FONT, fontSize: "9pt", bold: true, color: COLOR.slate700 },
    },
    xAxis: {
      textStyle: { typeface: FONT, fontSize: "11.5pt", color: COLOR.slate500 },
      line: { style: "solid", fill: COLOR.slate300, width: 1 },
      majorGridlines: null,
    },
    yAxis: {
      min: 0,
      max: 100,
      majorUnit: 20,
      numberFormatCode: '0"%"',
      textStyle: { typeface: FONT, fontSize: "11.5pt", color: COLOR.slate500 },
      majorGridlines: { style: "solid", fill: COLOR.slate200, width: 1 },
      line: { style: "solid", fill: COLOR.slate300, width: 1 },
    },
  });
  addText(slide, {
    name: "Tone details heading",
    text: "ALL THREE RETRIEVAL SYSTEMS",
    left: 770,
    top: 212,
    width: 300,
    height: 22,
    size: 11.5,
    bold: true,
    color: COLOR.slate500,
  });
  const details = [
    ["4/5", "neutral questions correct"],
    ["5/5", "confident questions correct"],
    ["1", "confident-only success"],
    ["0", "neutral-only success"],
  ];
  details.forEach(([value, label], i) => {
    const y = 253 + i * 78;
    addText(slide, {
      name: `Tone value ${i + 1}`,
      text: value,
      left: 770,
      top: y,
      width: 90,
      height: 36,
      size: 24,
      bold: true,
      color: COLOR.navy,
    });
    addText(slide, {
      name: `Tone label ${i + 1}`,
      text: label,
      left: 875,
      top: y + 5,
      width: 300,
      height: 30,
      size: 15.5,
      color: COLOR.slate600,
    });
  });
  addText(slide, {
    name: "Tone statistic",
    text: "McNemar p = 1.00",
    left: 770,
    top: 578,
    width: 330,
    height: 28,
    size: 17,
    bold: true,
    color: COLOR.teal,
  });

  setNotes(
    slide,
    [
      "This analysis uses five matched claim pairs. The neutral and confident versions ask about the same misconception.",
      "S1, S2 and S3 all improve from four of five neutral successes to five of five confident successes. One pair is confident-only correct and none are neutral-only correct.",
      "The result shows no confidence-pressure penalty in this small sample. It does not show that confidence never matters.",
    ],
    ["Matched-tone analysis in test_comparison_evidencefix.json."],
  );
}

// Slide 10: error analysis
{
  const slide = presentation.slides.add();
  addBodyFrame(slide, {
    kicker: "ERROR ANALYSIS",
    title: "All retrieval systems miss the same counterexample",
    subtitle: "S1 and S2 fail once; S3 fails twice including the same shared edge case",
    page: 10,
    source: "Source: RESULTS.md and evidence-aligned judged outputs in data/system_runs/.",
  });

  const cases = [
    {
      label: "CASE 1",
      title: "FAIR-RAG iteration evidence",
      observed:
        "All three retrieval systems reject the universal claim, but none retrieves the TriviaQA counterexample showing that extra iterations can hurt.",
      lesson: "Add a second retrieval pass that explicitly searches for counterexamples.",
      color: COLOR.amber,
      fill: COLOR.amberPale,
    },
    {
      label: "CASE 2",
      title: "SETR ablation components",
      observed:
        "S3 distinguishes general chain-of-thought from IRI reasoning, while the benchmark groups them under one broad component.",
      lesson: "Clarify how finely the benchmark should split ablation components.",
      color: COLOR.slate500,
      fill: COLOR.white,
    },
  ];

  cases.forEach((item, i) => {
    const x = 72 + i * 570;
    addRect(slide, {
      name: `Error case ${i + 1}`,
      left: x,
      top: 198,
      width: 530,
      height: 348,
      fill: item.fill,
      radius: 16,
      line: { style: "solid", fill: i === 0 ? "#F7D794" : COLOR.slate200, width: 1 },
    });
    addText(slide, {
      name: `Error case label ${i + 1}`,
      text: item.label,
      left: x + 28,
      top: 224,
      width: 120,
      height: 20,
      size: 11.5,
      bold: true,
      color: item.color,
    });
    addText(slide, {
      name: `Error case title ${i + 1}`,
      text: item.title,
      left: x + 28,
      top: 258,
      width: 465,
      height: 46,
      size: 23,
      bold: true,
      color: COLOR.navy,
    });
    addText(slide, {
      name: `Error case observation ${i + 1}`,
      text: item.observed,
      left: x + 28,
      top: 325,
      width: 465,
      height: 92,
      size: 16.5,
      color: COLOR.slate700,
    });
    addRule(slide, x + 28, 440, 465, COLOR.slate200, 1);
    addText(slide, {
      name: `Error case lesson label ${i + 1}`,
      text: "WHAT TO FIX",
      left: x + 28,
      top: 460,
      width: 160,
      height: 20,
      size: 11,
      bold: true,
      color: item.color,
    });
    addText(slide, {
      name: `Error case lesson ${i + 1}`,
      text: item.lesson,
      left: x + 28,
      top: 487,
      width: 465,
      height: 45,
      size: 15.5,
      color: COLOR.slate700,
    });
  });

  addText(slide, {
    name: "Run integrity note",
    text:
      "The final scores use complete responses and the evidence-aligned judge. Earlier truncation and evidence-alignment runs are archived separately.",
    left: 72,
    top: 588,
    width: 1050,
    height: 44,
    size: 14.5,
    color: COLOR.slate600,
  });

  setNotes(
    slide,
    [
      "Start with the shared failure. All systems reject the universal claim but miss the concrete TriviaQA counterexample.",
      "This is a retrieval-coverage problem, not a model-size problem. A targeted second pass is the practical next step.",
      "S3 has one additional failure on an ambiguous SETR ablation reference. The benchmark should define evidence granularity more clearly.",
    ],
    ["RESULTS.md, EXPERIMENT_LOG.md, and S3 judged outputs."],
  );
}

// Slide 11: limitations and next steps
{
  const slide = presentation.slides.add();
  addBodyFrame(slide, {
    kicker: "NEXT STEPS",
    title: "The main finding is an evaluation lesson",
    subtitle: "Evidence alignment overturned the original result; human review remains open",
    page: 11,
    source: "Source: RESULTS.md and ANNOTATION_GUIDE.md; annotation state checked before the presentation build.",
  });

  const actions = [
    {
      number: "01",
      title: "Log exact evidence",
      text: "Persist every passage and identifier shown to the generator so the judge can audit the same context.",
    },
    {
      number: "02",
      title: "Test a new holdout",
      text: "Freeze the strict-prompt ablations, then evaluate them on questions not used for development.",
    },
    {
      number: "03",
      title: "Independent review",
      text: "Complete two-reviewer annotation and repeat the study with a separate judge model.",
    },
  ];

  actions.forEach((item, i) => {
    const x = 72 + i * 383;
    addText(slide, {
      name: `Next step number ${i + 1}`,
      text: item.number,
      left: x,
      top: 212,
      width: 60,
      height: 28,
      size: 13,
      bold: true,
      color: COLOR.teal,
    });
    addRule(slide, x, 249, 330, i === 0 ? COLOR.teal : COLOR.slate300, 2);
    addText(slide, {
      name: `Next step title ${i + 1}`,
      text: item.title,
      left: x,
      top: 276,
      width: 320,
      height: 48,
      size: 23,
      bold: true,
      color: COLOR.navy,
    });
    addText(slide, {
      name: `Next step body ${i + 1}`,
      text: item.text,
      left: x,
      top: 340,
      width: 320,
      height: 112,
      size: 17,
      color: COLOR.slate700,
    });
  });

  addRect(slide, {
    name: "Conclusion rule",
    left: 72,
    top: 525,
    width: 1136,
    height: 2,
    fill: COLOR.slate200,
  });
  addText(slide, {
    name: "Conclusion",
    text:
      "A larger agent score is not evidence of a better agent until the generator and the judge audit the same evidence.",
    left: 72,
    top: 555,
    width: 1130,
    height: 72,
    size: 20,
    bold: true,
    color: COLOR.teal,
  });

  setNotes(
    slide,
    [
      "Close on the methodological lesson. The corrected result does not support a claim-level gating advantage.",
      "Explain that the strongest contribution is the evidence audit and the negative result, not a favorable score for S3.",
      "The next experiment must use a new holdout, independent human annotation and a separate judge model.",
    ],
    ["RESULTS.md and ANNOTATION_GUIDE.md."],
  );
}

await fs.mkdir(BUILD_DIR, { recursive: true });
await fs.mkdir(PREVIEW_DIR, { recursive: true });

for (const [index, renderedSlide] of presentation.slides.items.entries()) {
  const stem = `slide-${String(index + 1).padStart(2, "0")}`;
  const png = await presentation.export({ slide: renderedSlide, format: "png", scale: 1 });
  await fs.writeFile(
    path.join(PREVIEW_DIR, `${stem}.png`),
    new Uint8Array(await png.arrayBuffer()),
  );
}

const pptx = await PresentationFile.exportPptx(presentation);
await pptx.save(DRAFT_PPTX);

console.log(JSON.stringify({ draft: DRAFT_PPTX, slides: presentation.slides.items.length }, null, 2));
