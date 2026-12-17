What a diagram meets when TeX Live lacks a file it needs: the message must
name the file and send the reader to README.md, not to the diagram's TeX.
A TikZ library that doesn't exist is the diagram's own error. Run by
`site/tests/test_diagrams.py` (`make test-diagrams`).

```{.tikz fig-alt="Test: a package file TeX Live lacks." expect="reject" error="TeX Live lacks no-such-package.sty"}
\input{no-such-package.sty}
\begin{tikzpicture}\draw (0,0) -- (1,1);\end{tikzpicture}
```

```{.tikz fig-alt="Test: a TikZ library that doesn't exist." expect="reject" error="I did not find the tikz library 'nosuchlibrary'"}
\usetikzlibrary{nosuchlibrary}
\begin{tikzpicture}\draw (0,0) -- (1,1);\end{tikzpicture}
```
