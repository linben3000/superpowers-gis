import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

export const name = "superpowers-gis";
export const inject = ["skills", "systemPrompt"];

const packageRoot = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const skillsRoot = path.join(packageRoot, "skills");
const bootstrapPath = path.join(skillsRoot, "using-superpowers", "SKILL.md");

// Keep the bundle independent of a particular dsh installation. This is the
// public rank used by dsh-skill for packaged/bundled filesystem providers.
const BUNDLED_SKILL_RANK = 600;
const BOOTSTRAP_MARKER = "superpowers:using-superpowers bootstrap for deepseek-harness";
const EXTREMELY_IMPORTANT_MARKER = "<EXTREMELY_IMPORTANT>";

export function apply(ctx) {
  ctx.effect(() => {
    const disposeProvider = ctx.skills.registerProvider(() => createSkillProvider());
    const disposePrompt = ctx.systemPrompt.section({
      name: "superpowers-gis:bootstrap",
      order: 50,
      text: readBootstrap(),
      interpolate: false,
      replacement: "The Superpowers GIS bootstrap has changed.",
      retirement: "The Superpowers GIS bootstrap is no longer active.",
    });

    return () => {
      disposePrompt?.();
      disposeProvider?.();
    };
  });
}

function createSkillProvider() {
  return {
    name: "superpowers-gis",
    async list() {
      return discoverSkills();
    },
    async get(candidate) {
      const file = candidate.locator?.file;
      if (typeof file !== "string") return undefined;
      return readSkill(file, candidate);
    },
  };
}

function discoverSkills() {
  if (!fs.existsSync(skillsRoot)) return [];

  const candidates = [];
  for (const entry of fs.readdirSync(skillsRoot, { withFileTypes: true })) {
    const file = entry.isDirectory()
      ? path.join(skillsRoot, entry.name, "SKILL.md")
      : entry.name.endsWith(".md")
        ? path.join(skillsRoot, entry.name)
        : undefined;
    if (!file || !fs.existsSync(file)) continue;

    const parsed = parseSkill(file);
    if (!parsed) continue;
    candidates.push({
      ...parsed,
      name: toDshSkillName(parsed.name),
      path: file,
      source: "bundled",
      provider: "superpowers-gis",
      rank: BUNDLED_SKILL_RANK,
      locator: { file },
      resourceBase: { kind: "directory", path: path.dirname(file) },
    });
  }
  return candidates;
}

function readSkill(file, candidate) {
  const parsed = parseSkill(file);
  if (!parsed) return undefined;
  return {
    ...candidate,
    ...parsed,
    name: candidate.name,
    path: file,
    content: parsed.content,
    locator: { file },
  };
}

function toDshSkillName(name) {
  // dsh-skill requires kebab-case names, while the shared catalog predates
  // that rule and contains one underscore-based skill name.
  return name.replace(/_/g, "-");
}

function parseSkill(file) {
  let raw;
  try {
    raw = fs.readFileSync(file, "utf8");
  } catch {
    return undefined;
  }

  const match = raw.match(/^---\r?\n([\s\S]*?)\r?\n---\r?\n?([\s\S]*)$/);
  if (!match) return undefined;

  const frontmatter = {};
  for (const line of match[1].split(/\r?\n/)) {
    const separator = line.indexOf(":");
    if (separator <= 0 || /^\s/.test(line)) continue;
    const key = line.slice(0, separator).trim();
    let value = line.slice(separator + 1).trim();
    if (/^(['"]).*\1$/.test(value)) value = value.slice(1, -1);
    frontmatter[key] = value;
  }

  if (!frontmatter.name || !frontmatter.description) return undefined;
  return {
    name: frontmatter.name,
    description: frontmatter.description,
    invocation: {
      modelInvocable: frontmatter["disable-model-invocation"] !== "true",
      userInvocable: frontmatter["user-invocable"] !== "false",
    },
    content: match[2].trim(),
  };
}

function readBootstrap() {
  let body;
  try {
    body = parseSkill(bootstrapPath)?.content;
  } catch {
    body = undefined;
  }
  if (!body) return "";

  return `${EXTREMELY_IMPORTANT_MARKER}
${BOOTSTRAP_MARKER}

You have superpowers.

The using-superpowers skill content is included below and is already loaded for this DeepSeek Harness session. Follow it now. Do not try to load using-superpowers again.

${body}

## DeepSeek Harness tool mapping

When a skill requests an action, use the corresponding DeepSeek Harness tool:
- Invoke a skill → \`skill\`
- Read files → \`read\`
- Create or edit files → \`write\`, \`edit\`, or \`apply_patch\`
- Run shell commands → \`bash\` or \`pwsh\`
- Search files → \`grep\`, \`glob\`
- Track tasks → \`todo_write\` when available
- Delegate work → \`subagent\` when available
- Fetch/search the web → \`web_fetch\`, \`web_search\`
</${EXTREMELY_IMPORTANT_MARKER.slice(1)}`;
}
