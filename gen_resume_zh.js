/**
 * gen_resume_zh.js · 中文简历硬模板
 * ====================================================================
 *
 * ⚠️ 重要：这是一个"硬模板"。所有格式参数（字体、字号、颜色、间距、
 * 页边距、对齐方式）全部锁死在 STYLE 常量中。Claude Code 唯一要做的事
 * 是**准备 content.json**，然后运行：
 *
 *     node gen_resume_zh.js <content.json> <output.docx>
 *
 * 不要修改本文件中 STYLE 常量以下的任何内容（除非用户明确要求改设计）。
 *
 * --------------------------------------------------------------------
 * 字体渲染说明（解决"邓"字渲染成"郧"的问题）
 * --------------------------------------------------------------------
 * docx-js 默认只设置 ASCII font slot，中文走 East Asian slot。
 * 必须同时在 run 上设置 4 个 slot：ascii / eastAsia / hAnsi / cs。
 * 本模板用 makeRun() 统一处理，每个文字片段都走这个函数。
 *
 * --------------------------------------------------------------------
 * content.json 数据结构
 * --------------------------------------------------------------------
 * {
 *   "name": "{中文名}",
 *   "contact": "{手机号} | {email} | {毕业届}届在读",
 *   "sections": [
 *     {
 *       "title": "教育经历",
 *       "entries": [
 *         {
 *           "left": "{school}",                 // 公司/学校名（加粗黑）
 *           "leftSub": "{专业} · 本科",          // 部门/专业（斜体灰，可省）
 *           "right": "{开始} - {结束}",           // 时间（右对齐灰）
 *           "rightSub": "{地点}",                 // 地点（可省）
 *           "bullets": [
 *             { "label": "GPA", "text": "{分数}（{排名}）" },
 *             { "text": "无 label 的 bullet 也支持" }
 *           ]
 *         }
 *       ]
 *     }
 *   ]
 * }
 * ====================================================================
 */

const fs = require("fs");
const path = require("path");
const {
  Document,
  Packer,
  Paragraph,
  TextRun,
  HeadingLevel,
  AlignmentType,
  TabStopType,
  TabStopPosition,
  ShadingType,
  BorderStyle,
  LevelFormat,
  convertInchesToTwip,
  convertMillimetersToTwip,
} = require("docx");

// ====================================================================
// STYLE · 所有格式参数（锁死，不允许 Claude Code 改动）
// ====================================================================

const FONT = "微软雅黑"; // 统一中英文字体

// 字号单位：half-points（22 = 11pt）
const SIZE = {
  name: 32,        // 16pt - 姓名（适度收敛，给水位调节留余量）
  contact: 18,     // 9pt  - 联系方式
  section: 22,     // 11pt - section 标题
  entryLeft: 21,   // 10.5pt - 公司/学校名
  entrySub: 18,    // 9pt  - 部门/角色
  entryRight: 18,  // 9pt  - 时间
  bullet: 19,      // 9.5pt - 正文 bullet
  label: 19,       // 9.5pt - 加粗标签
};

const COLOR = {
  name: "000000",         // 纯黑
  contact: "888888",      // 灰
  sectionBar: "4183FE",   // 深蓝竖条
  sectionBg: "F5F8FD",    // 浅蓝灰背景
  sectionText: "4183FE",  // section 文字 = 深蓝
  entryLeft: "333333",    // 深灰偏黑
  entrySub: "555555",     // 斜体灰
  entryRight: "555555",   // 时间灰
  bulletLabel: "000000",  // 加粗标签黑
  bulletText: "000000",   // 正文黑
};

// 间距单位：twentieths of a point（240 = 12pt 行距）
const SPACING = {
  nameAfter: 8,
  contactAfter: 20,
  sectionBefore: 30,
  sectionAfter: 16,
  entryHeaderBefore: 18,
  entryHeaderAfter: 6,
  entrySubAfter: 6,
  bulletBefore: 0,
  bulletAfter: 6,
  lineRule: "auto",
  bulletLine: 240, // 1.0 倍行距
};

// 页边距（紧凑但留缓冲：上下 0.85cm，左右 1cm）
const PAGE_MARGIN = {
  top: convertMillimetersToTwip(8.5),
  bottom: convertMillimetersToTwip(8.5),
  left: convertMillimetersToTwip(10),
  right: convertMillimetersToTwip(10),
};

// A4 尺寸（默认就是 A4，但显式写出来）
const PAGE_SIZE = {
  width: convertMillimetersToTwip(210),
  height: convertMillimetersToTwip(297),
};

// ====================================================================
// 工具函数：makeRun（解决 CJK 字体渲染问题）
// ====================================================================

/**
 * 创建一个 TextRun，强制四个字体 slot 都用 FONT。
 * 这是中文字体能正确渲染的关键。
 */
function makeRun(text, opts = {}) {
  return new TextRun({
    text: text,
    font: {
      name: FONT,
      eastAsia: FONT,
      hAnsi: FONT,
      cs: FONT,
      ascii: FONT,
    },
    size: opts.size || SIZE.bullet,
    color: opts.color || COLOR.bulletText,
    bold: !!opts.bold,
    italics: !!opts.italic,
  });
}

// ====================================================================
// 段落生成器
// ====================================================================

function pName(name) {
  return new Paragraph({
    alignment: AlignmentType.CENTER,
    spacing: { after: SPACING.nameAfter, line: 280, lineRule: SPACING.lineRule },
    children: [
      makeRun(name, { size: SIZE.name, bold: true, color: COLOR.name }),
    ],
  });
}

function pContact(contact) {
  return new Paragraph({
    alignment: AlignmentType.CENTER,
    spacing: { after: SPACING.contactAfter },
    children: [
      makeRun(contact, { size: SIZE.contact, color: COLOR.contact }),
    ],
  });
}

/**
 * Section 标题：深蓝竖条 + 浅蓝灰背景 + 深蓝加粗文字
 * 通过左边框模拟竖条；段落底纹模拟背景色
 */
function pSection(title) {
  return new Paragraph({
    spacing: { before: SPACING.sectionBefore, after: SPACING.sectionAfter, line: 260, lineRule: SPACING.lineRule },
    shading: {
      type: ShadingType.CLEAR,
      color: "auto",
      fill: COLOR.sectionBg,
    },
    border: {
      left: { color: COLOR.sectionBar, space: 8, style: BorderStyle.SINGLE, size: 24 },
    },
    indent: { left: 120 }, // section 标题左缩，让竖条和文字之间有点空气
    children: [
      makeRun(title, { size: SIZE.section, bold: true, color: COLOR.sectionText }),
    ],
  });
}

/**
 * Entry header: 左侧公司/学校名 + 右侧时间
 * 用 tab stop + right align tab 实现两端对齐
 */
function pEntryHeader(left, right) {
  return new Paragraph({
    spacing: { before: SPACING.entryHeaderBefore, after: SPACING.entryHeaderAfter, line: 260, lineRule: SPACING.lineRule },
    tabStops: [
      { type: TabStopType.RIGHT, position: 10620 }, // 约 18.7cm（A4 减页边距）
    ],
    children: [
      makeRun(left, { size: SIZE.entryLeft, bold: true, color: COLOR.entryLeft }),
      makeRun("\t", { size: SIZE.entryRight }),
      makeRun(right || "", { size: SIZE.entryRight, color: COLOR.entryRight }),
    ],
  });
}

/**
 * Entry sub: 部门/专业（斜体灰） + 地点（右对齐灰，可省）
 */
function pEntrySub(leftSub, rightSub) {
  if (!leftSub && !rightSub) return null;
  return new Paragraph({
    spacing: { after: SPACING.entrySubAfter, line: 240, lineRule: SPACING.lineRule },
    tabStops: [
      { type: TabStopType.RIGHT, position: 10620 },
    ],
    children: [
      makeRun(leftSub || "", { size: SIZE.entrySub, italic: true, color: COLOR.entrySub }),
      makeRun("\t", { size: SIZE.entrySub }),
      makeRun(rightSub || "", { size: SIZE.entrySub, color: COLOR.entryRight }),
    ],
  });
}

/**
 * Bullet 行：用 "• " 前缀手动模拟圆点（避免 docx-js numbering 在 CJK 环境的对齐坑）
 * label（如"行业研究："）加粗，text 正常
 */
function pBullet({ label, text }) {
  const children = [
    makeRun("• ", { size: SIZE.bullet, color: COLOR.bulletText, bold: true }),
  ];
  if (label) {
    children.push(makeRun(label + "：", { size: SIZE.label, bold: true, color: COLOR.bulletLabel }));
  }
  children.push(makeRun(text || "", { size: SIZE.bullet, color: COLOR.bulletText }));

  return new Paragraph({
    spacing: { before: SPACING.bulletBefore, after: SPACING.bulletAfter, line: SPACING.bulletLine, lineRule: SPACING.lineRule },
    indent: { left: 180, hanging: 180 }, // 悬挂缩进：bullet 符号顶左边
    children,
  });
}

// ====================================================================
// 主组装
// ====================================================================

function buildDoc(content) {
  const children = [];

  // 姓名 + 联系方式
  if (content.name) children.push(pName(content.name));
  if (content.contact) children.push(pContact(content.contact));

  // 各 section
  for (const section of content.sections || []) {
    children.push(pSection(section.title));

    for (const entry of section.entries || []) {
      // entry header（左公司 + 右时间）
      if (entry.left || entry.right) {
        children.push(pEntryHeader(entry.left || "", entry.right || ""));
      }
      // entry sub（部门 + 地点）
      const sub = pEntrySub(entry.leftSub, entry.rightSub);
      if (sub) children.push(sub);

      // bullets
      for (const b of entry.bullets || []) {
        children.push(pBullet(b));
      }
    }
  }

  return new Document({
    creator: "Resume Workflow",
    title: content.name ? `${content.name}_简历` : "简历",
    styles: {
      default: {
        document: {
          run: {
            font: {
              name: FONT,
              eastAsia: FONT,
              hAnsi: FONT,
              cs: FONT,
              ascii: FONT,
            },
          },
        },
      },
    },
    sections: [
      {
        properties: {
          page: {
            size: { width: PAGE_SIZE.width, height: PAGE_SIZE.height },
            margin: PAGE_MARGIN,
          },
        },
        children,
      },
    ],
  });
}

// ====================================================================
// CLI 入口
// ====================================================================

async function main() {
  const [, , inJson, outDocx] = process.argv;
  if (!inJson || !outDocx) {
    console.error("用法: node gen_resume_zh.js <content.json> <output.docx>");
    process.exit(1);
  }

  const contentPath = path.resolve(inJson);
  const content = JSON.parse(fs.readFileSync(contentPath, "utf-8"));

  const doc = buildDoc(content);
  const buffer = await Packer.toBuffer(doc);
  fs.writeFileSync(path.resolve(outDocx), buffer);

  console.log(`✅ 已生成: ${outDocx}`);
}

if (require.main === module) {
  main().catch((e) => {
    console.error("❌ 生成失败:", e);
    process.exit(1);
  });
}

module.exports = { buildDoc, FONT, STYLE: { SIZE, COLOR, SPACING, PAGE_MARGIN, PAGE_SIZE } };
