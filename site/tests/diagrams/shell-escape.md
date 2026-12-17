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
