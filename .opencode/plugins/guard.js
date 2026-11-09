// The course guard for OpenCode: runs .claude/hooks/guard.py before every tool call and blocks it on exit 2.
// Same rules as in Claude Code; see docs/hidden-material.md.
export const CourseGuard = async ({ $, worktree, directory }) => ({
  "tool.execute.before": async (input, output) => {
    const event = JSON.stringify({ tool_name: input.tool, tool_input: output.args, cwd: directory })
    const guard = process.env.COURSE_GUARD || `${worktree}/.claude/hooks/guard.py`
    const r = await $`python3 ${guard} < ${new Response(event)}`
      .env({ ...process.env, CLAUDE_PROJECT_DIR: process.env.COURSE_ROOT || worktree })
      .nothrow()
      .quiet()
    if (r.exitCode !== 0) throw new Error(r.stderr.toString().trim() || "Blocked by the course guard.")
  },
})
