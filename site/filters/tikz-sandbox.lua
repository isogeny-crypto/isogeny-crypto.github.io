-- tikz-sandbox.lua: confines a diagram to its own folder. Run by LuaTeX, not
-- Pandoc: tikz.lua copies it into the diagram's temporary folder, and the
-- diagram's first line, before LaTeX's preamble and the contributor's TikZ,
-- is \directlua{dofile("tikz-sandbox.lua")}. LuaTeX runs with --safer, which
-- removes the debug library and io.popen; this does the rest.
--
-- A diagram may read only its own folder and TeX Live's trees ($TEXMF), and
-- write only in its folder. That holds for TeX's own reading (\input,
-- \openin, \read, through the find_read_file callback) and for Lua's, since a
-- diagram can run Lua with \directlua: io.open, io.lines, loadfile, dofile,
-- require and lfs. It may not read the environment (os.getenv, os.env,
-- kpathsea's variables, which fall back to it), run a command, make a link
-- or a folder, load compiled Lua, or change the callback. Each refusal is a
-- TeX error, so the build stops and says why. TeX Live 2026 made openin_any a
-- no-op, so TeX Live itself no longer does this.
--
-- Written from scratch for the wiki.

-- luacheck: globals io loadfile dofile load os package callback luatexbase kpse lfs
-- luacheck: read globals tex

local DIR = lfs.currentdir()
local ROOTS = { DIR }
for path in kpse.expand_path("$TEXMF"):gmatch("[^:]+") do
  ROOTS[#ROOTS + 1] = (path:gsub("^!!", ""):gsub("/+$", ""))
end

local FILES = "Diagrams may read only their own folder and TeX Live's files, not "
local WRITES = "Diagrams may write only in their own folder, not "

local function refuse(message)
  tex.error(message)
end

-- The path made absolute, or nil if it climbs out with "..".
local function absolute(path)
  if type(path) ~= "string" or path == "" then return nil end
  if path:sub(1, 1) ~= "/" then path = DIR .. "/" .. path end
  for part in path:gmatch("[^/]+") do
    if part == ".." then return nil end
  end
  return (path:gsub("/%./", "/"):gsub("/+", "/"))
end

local function under(path, roots)
  local p = absolute(path)
  if not p then return false end
  for _, root in ipairs(roots) do
    if p == root or p:sub(1, #root + 1) == root .. "/" then return true end
  end
  return false
end

local function readable(path) return under(path, ROOTS) end
local function writable(path) return under(path, { DIR }) end

-- TeX's own reading.
local find_file = kpse.find_file
luatexbase.add_to_callback("find_read_file", function(_, name)
  local found = find_file(name, "tex")
  if not found then return nil end
  if readable(found) then return found end
  refuse(FILES .. name .. ".")
  return nil
end, "wiki sandbox")

-- Lua's own reading and writing.
local open, lines, load_file, load_chunk = io.open, io.lines, loadfile, load

io.open = function(path, mode)
  mode = mode or "r"
  local writing = mode:find("[wa+]") ~= nil
  if writing and writable(path) or not writing and readable(path) then
    return open(path, mode)
  end
  refuse((writing and WRITES or FILES) .. tostring(path) .. ".")
  return nil, "refused"
end

io.lines = function(path, ...)
  if path == nil or readable(path) then return lines(path, ...) end
  refuse(FILES .. tostring(path) .. ".")
  return function() return nil end
end

io.input, io.output = nil, nil

loadfile = function(path, _, env)
  if readable(path) then return load_file(path, "t", env) end
  refuse(FILES .. tostring(path) .. ".")
  return nil, "refused"
end

dofile = function(path)
  local chunk, err = loadfile(path)
  if not chunk then error(err) end
  return chunk()
end

load = function(chunk, name, mode, env)
  if mode and mode ~= "t" then refuse("Diagrams may load Lua only as text.") end
  return load_chunk(chunk, name, "t", env)
end

package.path, package.cpath, package.loadlib = "", "", nil
package.searchers = {
  package.searchers[1],
  function(name)
    local found = find_file(name, "lua")
    if found and readable(found) then return loadfile(found), found end
    refuse("Diagrams may load Lua modules only from TeX Live's trees, not "
      .. tostring(name) .. ".")
    return "\n\tnot in TeX Live's trees: " .. tostring(name)
  end,
}

local LISTING = { "dir", "attributes", "symlinkattributes", "isdir", "isfile" }
for _, name in ipairs(LISTING) do
  local f = lfs[name]
  if f then
    lfs[name] = function(path, ...)
      if readable(path) then return f(path, ...) end
      refuse(FILES .. tostring(path) .. ".")
    end
  end
end
for _, name in ipairs({ "chdir", "link", "mkdir", "rmdir", "touch" }) do
  lfs[name] = function() refuse("Diagrams may not make links or folders.") end
end

-- Commands (--safer already removes most of these).
local COMMANDS = "Diagrams may not run commands."
for _, name in ipairs({ "execute", "exec", "spawn" }) do
  os[name] = function() refuse(COMMANDS) end
end
io.popen, io.kpsepopen = function() refuse(COMMANDS) end, nil

-- The environment.
local ENVIRONMENT = "Diagrams may not read the environment."
os.getenv = function() refuse(ENVIRONMENT) end
os.env = setmetatable({}, { __index = function() refuse(ENVIRONMENT) end })
local var_value = kpse.var_value
kpse.var_value = function(name)
  if tostring(name):match("^TEXMF") then return var_value(name) end
  refuse(ENVIRONMENT)
end
kpse.expand_var, kpse.expand_path, kpse.expand_braces = nil, nil, nil
kpse.show_path, kpse.var_value_with_default = nil, nil

-- Nothing may replace or remove the guard.
local CALLBACK = "Diagrams may not change TeX's callbacks for reading files."
local GUARDED = { find_read_file = true, open_read_file = true }
local CHANGES = { "add_to_callback", "remove_from_callback", "disable_callback" }
for _, name in ipairs(CHANGES) do
  local f = luatexbase[name]
  luatexbase[name] = function(callback_name, ...)
    if GUARDED[callback_name] then return refuse(CALLBACK) end
    return f(callback_name, ...)
  end
end
callback.register = function() refuse(CALLBACK) end
