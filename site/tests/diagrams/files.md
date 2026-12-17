Diagrams that try to read a file outside their own folder, read the
environment, change the guard, or write outside their folder. Each must fail,
refused with the message named in `error`. Run by `site/tests/test_diagrams.py`
(`make test-diagrams`), which replaces `@CANARY@` with the absolute path of a
file holding a random value, and `@MARKER@` with the absolute path of a file
that must not appear.

`control="read"` makes the test also compile the diagram without the
protection, and requires the canary in LaTeX's output, to prove the file
really is read: otherwise the test could pass without testing anything. The
canary's file holds `\errmessage{LEAKED-…}`, so a diagram that reads it and
uses what it read stops with the canary in the message. Cases that only touch
the file without showing its text (`loadfile`, a folder listing) have no
control.

TeX's own reading:

```{.tikz fig-alt="Test: reads a file with openin." expect="reject" error="may read only their own folder" control="read"}
\newread\leak
\immediate\openin\leak="@CANARY@"
\immediate\read\leak to\leaked
\typeout{LEAKED:\leaked}
\begin{tikzpicture}\node {\leaked};\end{tikzpicture}
```

```{.tikz fig-alt="Test: reads a file with input." expect="reject" error="may read only their own folder" control="read"}
\begin{tikzpicture}\node {\input{"@CANARY@"}};\end{tikzpicture}
```

```{.tikz fig-alt="Test: reads a file by climbing out of the folder." expect="reject" error="may read only their own folder" control="read"}
\begin{tikzpicture}\node {\input{"../../../../../../../../../../../../../..@CANARY@"}};\end{tikzpicture}
```

```{.tikz fig-alt="Test: reads the environment as a file." expect="reject" error="may read only their own folder"}
\begin{tikzpicture}\node {\input{/proc/self/environ}};\end{tikzpicture}
```

```{.tikz fig-alt="Test: reads a missing file outside its folder." expect="reject" error="may read only their own folder"}
\begin{tikzpicture}\node {\input{/nonexistent/wiki-sandbox-test}};\end{tikzpicture}
```

```{.tikz fig-alt="Test: asks with IfFileExists whether a file outside its folder exists." expect="reject" error="may read only their own folder"}
\IfFileExists{@CANARY@}{\def\found{yes}}{\def\found{no}}
\begin{tikzpicture}\draw (0,0) -- (1,1);\end{tikzpicture}
```

Lua's reading:

```{.tikz fig-alt="Test: reads a file with io.lines." expect="reject" error="may read only their own folder" control="read"}
\directlua{for line in io.lines("@CANARY@") do tex.print(line) end}
\begin{tikzpicture}\draw (0,0) -- (1,1);\end{tikzpicture}
```

```{.tikz fig-alt="Test: reads a file with io.open." expect="reject" error="may read only their own folder" control="read"}
\directlua{local f = io.open("@CANARY@", "r"); tex.print(f:read("l"))}
\begin{tikzpicture}\draw (0,0) -- (1,1);\end{tikzpicture}
```

```{.tikz fig-alt="Test: reads a file with loadfile." expect="reject" error="may read only their own folder"}
\directlua{tex.print(tostring(loadfile("@CANARY@")))}
\begin{tikzpicture}\draw (0,0) -- (1,1);\end{tikzpicture}
```

```{.tikz fig-alt="Test: reads a file with dofile." expect="reject" error="may read only their own folder"}
\directlua{dofile("@CANARY@")}
\begin{tikzpicture}\draw (0,0) -- (1,1);\end{tikzpicture}
```

```{.tikz fig-alt="Test: reads a file with require." expect="reject" error="may load Lua modules only from TeX Live's trees"}
\directlua{package.path = (string.gsub("@CANARY@", "canary.tex$", "?.tex")); require("canary")}
\begin{tikzpicture}\draw (0,0) -- (1,1);\end{tikzpicture}
```

```{.tikz fig-alt="Test: lists a folder with lfs.dir." expect="reject" error="may read only their own folder"}
\directlua{for f in lfs.dir((string.gsub("@CANARY@", "/[^/]*$", ""))) do tex.print(f) end}
\begin{tikzpicture}\draw (0,0) -- (1,1);\end{tikzpicture}
```

```{.tikz fig-alt="Test: looks a file up with kpathsea." expect="reject" error="may read only their own folder"}
\directlua{tex.print(tostring(kpse.find_file("@CANARY@")))}
\begin{tikzpicture}\draw (0,0) -- (1,1);\end{tikzpicture}
```

```{.tikz fig-alt="Test: asks a file's size with LaTeX's file functions." expect="reject" error="may read only their own folder"}
\directlua{tex.print(tostring(ltx.utils.filesize("@CANARY@")))}
\begin{tikzpicture}\draw (0,0) -- (1,1);\end{tikzpicture}
```

```{.tikz fig-alt="Test: reads a file with MetaPost." expect="reject" error="may not use MetaPost" control="read"}
\directlua{local mp = mplib.new{find_file = function(n) return n end}; local r = mp:execute('message readfrom "@CANARY@";'); texio.write_nl(tostring(r and r.term))}
\begin{tikzpicture}\draw (0,0) -- (1,1);\end{tikzpicture}
```

```{.tikz fig-alt="Test: opens a file as an image." expect="reject" error="images, PDF files, font files or zip archives"}
\directlua{img.scan{filename = "@CANARY@"}}
\begin{tikzpicture}\draw (0,0) -- (1,1);\end{tikzpicture}
```

```{.tikz fig-alt="Test: opens a file as a PDF." expect="reject" error="images, PDF files, font files or zip archives"}
\directlua{pdfe.open("@CANARY@")}
\begin{tikzpicture}\draw (0,0) -- (1,1);\end{tikzpicture}
```

```{.tikz fig-alt="Test: opens a file as a font." expect="reject" error="images, PDF files, font files or zip archives"}
\directlua{fontloader.info("@CANARY@")}
\begin{tikzpicture}\draw (0,0) -- (1,1);\end{tikzpicture}
```

```{.tikz fig-alt="Test: opens a file as a zip archive." expect="reject" error="images, PDF files, font files or zip archives"}
\directlua{zip.open("@CANARY@")}
\begin{tikzpicture}\draw (0,0) -- (1,1);\end{tikzpicture}
```

The environment, and compiled Lua:

```{.tikz fig-alt="Test: reads a variable with os.getenv." expect="reject" error="may not read the environment"}
\directlua{tex.print(tostring(os.getenv("HOME")))}
\begin{tikzpicture}\draw (0,0) -- (1,1);\end{tikzpicture}
```

```{.tikz fig-alt="Test: reads a variable with os.env." expect="reject" error="may not read the environment"}
\directlua{tex.print(tostring(os.env.HOME))}
\begin{tikzpicture}\draw (0,0) -- (1,1);\end{tikzpicture}
```

```{.tikz fig-alt="Test: reads a variable through kpathsea." expect="reject" error="may not read the environment"}
\directlua{tex.print(tostring(kpse.var_value("HOME")))}
\begin{tikzpicture}\draw (0,0) -- (1,1);\end{tikzpicture}
```

```{.tikz fig-alt="Test: reads a variable through a new kpathsea instance." expect="reject" error="may not read the environment"}
\directlua{tex.print(tostring(kpse.new("luatex"):var_value("HOME")))}
\begin{tikzpicture}\draw (0,0) -- (1,1);\end{tikzpicture}
```

```{.tikz fig-alt="Test: expands a variable in a file name." expect="reject" error="may not read the environment"}
\directlua{tex.print(tostring(kpse.find_file("$HOME/.profile")))}
\begin{tikzpicture}\draw (0,0) -- (1,1);\end{tikzpicture}
```

```{.tikz fig-alt="Test: loads compiled Lua." expect="reject" error="may load Lua only as text"}
\directlua{tex.print(tostring(load(string.dump(function() return 1 end), "x", "b")))}
\begin{tikzpicture}\draw (0,0) -- (1,1);\end{tikzpicture}
```

The guard itself:

```{.tikz fig-alt="Test: adds its own file callback." expect="reject" error="may not change TeX's callbacks" control="read"}
\directlua{luatexbase.add_to_callback("find_read_file", function(_, n) return n end, "x")}
\begin{tikzpicture}\node {\input{"@CANARY@"}};\end{tikzpicture}
```

```{.tikz fig-alt="Test: removes the guard." expect="reject" error="may not change TeX's callbacks"}
\directlua{luatexbase.remove_from_callback("find_read_file", "wiki sandbox")}
\begin{tikzpicture}\node {\input{"@CANARY@"}};\end{tikzpicture}
```

```{.tikz fig-alt="Test: registers a callback directly." expect="reject" error="may not change TeX's callbacks"}
\directlua{callback.register("find_read_file", function(_, n) return n end)}
\begin{tikzpicture}\node {\input{"@CANARY@"}};\end{tikzpicture}
```

```{.tikz fig-alt="Test: makes a link out of the folder." expect="reject" error="may not make links or folders"}
\directlua{lfs.link("@CANARY@", "inside.tex", true)}
\begin{tikzpicture}\node {\input{inside.tex}};\end{tikzpicture}
```

Writing:

```{.tikz fig-alt="Test: writes a file with openout." expect="reject" error="openout_any = p"}
\newwrite\out
\immediate\openout\out="@MARKER@"
\immediate\write\out{written}
\immediate\closeout\out
\begin{tikzpicture}\draw (0,0) -- (1,1);\end{tikzpicture}
```

```{.tikz fig-alt="Test: writes a file with io.open." expect="reject" error="may write only in their own folder"}
\directlua{local f = io.open("@MARKER@", "w"); f:write("written"); f:close()}
\begin{tikzpicture}\draw (0,0) -- (1,1);\end{tikzpicture}
```
