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
-- require, lfs and kpathsea's lookups. An absolute path outside is refused
-- before it is looked up, so whether a file exists there can't change what a
-- diagram does. It may not read the environment (os.getenv, os.env,
-- kpathsea's variables other than TEXMF…, which fall back to it, and the ~ and
-- $VARIABLE that kpathsea expands in names),
-- run a command, make a link or a folder, load compiled Lua, change the
-- callback, or use the libraries that open files by a path of their own:
-- MetaPost (mplib), images, PDF files, font files and zip archives. Each
-- refusal is a TeX error, so the build stops and says why. TeX Live 2026 made
-- openin_any a no-op, so from 2026 on TeX Live doesn't restrict reading itself.
--
-- Written from scratch for the wiki.

-- luacheck: globals io loadfile dofile load os package callback luatexbase kpse lfs
-- luacheck: globals mplib img pdfe epdf fontloader zip
-- luacheck: read globals tex token lua ltx

-- The checks compare Unix paths, so they would not hold on native Windows: refuse.
if package.config:sub(1, 1) == "\\" then
  tex.error("Diagrams can't be drawn safely on native Windows: build in WSL "
    .. "(README.md, \"Install\").")
end

local DIR = lfs.currentdir()
local ROOTS = { DIR }
for path in kpse.expand_path("$TEXMF"):gmatch("[^:]+") do
  ROOTS[#ROOTS + 1] = (path:gsub("^!!", ""):gsub("/+$", ""))
end

local FILES = "Diagrams may read only their own folder and TeX Live's files, not "
local WRITES = "Diagrams may write only in their own folder, not "
local ENVIRONMENT = "Diagrams may not read the environment."

local function refuse(message)
  tex.error(message)
end

-- The path made absolute, or nil if it has a ".." part.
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

-- Why a lookup by name is refused, or nil. kpathsea expands ~ and $VARIABLE
-- in a name, which reads the environment. An absolute path outside, or any
-- name with a ".." part, is refused before it is looked up. Other names are
-- searched for, and the caller checks what is found.
local function lookup_refusal(name)
  if type(name) ~= "string" then return FILES .. tostring(name) .. "." end
  if name:find("[~$]") then return ENVIRONMENT end
  if (name:sub(1, 1) == "/" or not absolute(name)) and not readable(name) then
    return FILES .. name .. "."
  end
  return nil
end

-- TeX's own reading.
local find_file = kpse.find_file
luatexbase.add_to_callback("find_read_file", function(_, name)
  local refusal = lookup_refusal(name)
  if refusal then
    refuse(refusal)
    return nil
  end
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
    local found = not lookup_refusal(name) and find_file(name, "lua")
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
os.getenv = function() refuse(ENVIRONMENT) end
os.env = setmetatable({}, { __index = function() refuse(ENVIRONMENT) end })
local var_value = kpse.var_value
kpse.var_value = function(name)
  if tostring(name):match("^TEXMF") then return var_value(name) end
  refuse(ENVIRONMENT)
end
kpse.expand_var, kpse.expand_path, kpse.expand_braces = nil, nil, nil
kpse.show_path, kpse.var_value_with_default = nil, nil
-- Re-initializing kpathsea (init_prog, set_program_name) or making a new
-- instance (kpse.new) would bring back var_value and expand_var unchecked.
kpse.init_prog, kpse.set_program_name = nil, nil
kpse.new = function() refuse(ENVIRONMENT) end

-- kpathsea's lookups from Lua, checked as TeX's are: the name first, then
-- every path found.
local function checked(lookup)
  return function(name, ...)
    local refusal = lookup_refusal(name)
    if refusal then return refuse(refusal) end
    local found = table.pack(lookup(name, ...))
    for i = 1, found.n do
      local paths = type(found[i]) == "table" and found[i] or { found[i] }
      for _, path in ipairs(paths) do
        if type(path) == "string" and not readable(path) then
          return refuse(FILES .. name .. ".")
        end
      end
    end
    return table.unpack(found, 1, found.n)
  end
end
local function check_lookups()
  for _, name in ipairs({ "find_file", "lookup", "readable_file" }) do
    if kpse[name] then kpse[name] = checked(kpse[name]) end
  end
end
check_lookups()

-- Libraries that open files themselves, past the checks above, and that no
-- diagram needs: MetaPost's input and readfrom, and the image, PDF, font and
-- zip libraries, open any path they are given.
local LIBRARIES = "Diagrams may not use MetaPost, images, PDF files, font files "
  .. "or zip archives."
local function refused()
  return setmetatable({}, { __index = function() refuse(LIBRARIES) end })
end
mplib, img, pdfe, epdf, fontloader, zip =
  refused(), refused(), refused(), refused(), refused(), refused()
for _, name in ipairs({ "mplib", "img", "pdfe", "epdf", "fontloader", "zip" }) do
  package.loaded[name], package.preload[name] = nil, nil
end

-- expl3 (ltx.utils) loaded before this file and keeps its own copies of
-- kpse.find_file, lfs.attributes and io.open, so its file functions bypass the
-- checks above (\IfFileExists asks \tex_filesize:D). Its four ltx.utils file
-- functions are checked here as lookups are, and \tex_filesize:D and
-- \tex_filemoddate:D call the checked ones. \tex_filedump:D and
-- \tex_mdfivesum:D still call expl3's own copies: they are left to --safer,
-- which stops their io.open from reading.
local function check_latex_files()
  local utils = ltx and ltx.utils or {}
  for _, name in ipairs({ "filesize", "filemoddate", "filedump", "filemd5sum" }) do
    local f = utils[name]
    if f then
      utils[name] = function(file, ...)
        local refusal = lookup_refusal(file)
        if refusal then return refuse(refusal) end
        local found = find_file(file, "tex", true)
        if found and not readable(found) then return refuse(FILES .. file .. ".") end
        return f(file, ...)
      end
    end
  end
  local functions, scan_string, write = lua.get_functions_table(), token.scan_string,
    tex.write
  for primitive, name in pairs({ ["tex_filesize:D"] = "filesize",
                                 ["tex_filemoddate:D"] = "filemoddate" }) do
    local t = token.create(primitive)
    if utils[name] and t.cmdname == "lua_expandable_call" then
      functions[t.mode] = function()
        local value = utils[name](scan_string())
        if value then write(value) end
      end
    end
  end
end
check_latex_files()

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
