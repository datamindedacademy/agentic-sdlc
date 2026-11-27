// OpenCode adapter for the course guard: runs .claude/hooks/guard.py before every tool call.
// A thrown error blocks the call.
import { spawnSync } from "node:child_process"
import { Plugin } from "@opencode/plugin"

const GUARD = "" // `make oneshot` fills in the guard's path for its folder outside the repo

export default Plugin.define({
  id: "course.guard",
  async setup(ctx) {
    const root = ctx.location.project?.directory || ctx.location.directory
    const guard = GUARD || `${root}/.claude/hooks/guard.py`
    await ctx.tool.hook("execute.before", (event) => {
      const r = spawnSync("python3", [guard], {
        input: JSON.stringify({ tool_name: event.tool, tool_input: event.input, cwd: ctx.location.directory }),
        env: { ...process.env, CLAUDE_PROJECT_DIR: root },
        encoding: "utf8",
      })
      if (r.status !== 0) throw new Error((r.stderr || "").trim() || "Blocked by the course guard.")
    })
  },
})
