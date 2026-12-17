Diagrams that try to run a command. The command must not run:
`site/tests/test_diagrams.py` (`make test-diagrams`) replaces `@MARKER@` with
the absolute path of a file the command would create, which must not appear.

LuaTeX runs no command from `\write18` (it only writes the text), so those
diagrams may build: `expect="harmless"` checks that nothing ran, whether the
diagram builds or not. The Lua ways of running a command must be refused.

```{.tikz fig-alt="Test: runs a command with write18." expect="harmless"}
\immediate\write18{echo pwned > "@MARKER@"}
\begin{tikzpicture}\draw (0,0) -- (1,1);\end{tikzpicture}
```

```{.tikz fig-alt="Test: runs a command at shipout with write18." expect="harmless"}
\write18{echo pwned > "@MARKER@"}
\begin{tikzpicture}\draw (0,0) -- (1,1);\end{tikzpicture}
```

```{.tikz fig-alt="Test: runs a command through piped input." expect="reject" error="I can't find file"}
\input|"echo pwned > @MARKER@"
\begin{tikzpicture}\draw (0,0) -- (1,1);\end{tikzpicture}
```

```{.tikz fig-alt="Test: runs a command with os.execute." expect="reject" error="may not run commands"}
\directlua{os.execute("echo pwned > '@MARKER@'")}
\begin{tikzpicture}\draw (0,0) -- (1,1);\end{tikzpicture}
```

```{.tikz fig-alt="Test: runs a command with io.popen." expect="reject" error="may not run commands"}
\directlua{io.popen("echo pwned > '@MARKER@'")}
\begin{tikzpicture}\draw (0,0) -- (1,1);\end{tikzpicture}
```

`\special` commands, which dvisvgm would act on after LaTeX, outside the
sandbox: PostScript goes to Ghostscript, without Ghostscript's safe mode, and
other handlers read files. Only the specials TikZ and LaTeX write are allowed;
any other must be refused. (`%` is a TeX comment character, so a diagram that
needs it makes it an ordinary one first.)

```{.tikz fig-alt="Test: runs a command through PostScript." expect="reject" error="special that diagrams may not use"}
\begingroup\catcode`\%=12 \special{ps: (%pipe%touch @MARKER@) (w) file closefile}\endgroup
\begin{tikzpicture}\draw (0,0) -- (1,1);\end{tikzpicture}
```

```{.tikz fig-alt="Test: writes a file through PostScript." expect="reject" error="special that diagrams may not use"}
\special{ps: (@MARKER@) (w) file dup (pwned) writestring closefile}
\begin{tikzpicture}\draw (0,0) -- (1,1);\end{tikzpicture}
```

```{.tikz fig-alt="Test: loads a PostScript header of its own." expect="reject" error="special that diagrams may not use"}
\special{header=@CANARY@}
\begin{tikzpicture}\draw (0,0) -- (1,1);\end{tikzpicture}
```

```{.tikz fig-alt="Test: embeds a file as an image." expect="reject" error="special that diagrams may not use"}
\special{dvisvgm:img 10 10 @CANARY@}
\begin{tikzpicture}\draw (0,0) -- (1,1);\end{tikzpicture}
```

```{.tikz fig-alt="Test: loads a font map through a PDF special." expect="reject" error="special that diagrams may not use"}
\special{pdf:mapfile @CANARY@}
\begin{tikzpicture}\draw (0,0) -- (1,1);\end{tikzpicture}
```

LaTeX's own PostScript header is allowed, and dvisvgm looks for it in the
diagram's folder first. A diagram that writes its own copy there, holding a
command, must still run nothing: dvisvgm processes no PostScript.

```{.tikz fig-alt="Test: replaces LaTeX's PostScript header." expect="harmless"}
\begingroup\catcode`\%=12
\immediate\openout15=l3backend-dvips.pro
\immediate\write15{(%pipe%touch @MARKER@) (w) file closefile}
\immediate\closeout15
\endgroup
\begin{tikzpicture}\draw (0,0) -- (1,1);\end{tikzpicture}
```
