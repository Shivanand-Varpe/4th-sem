# 4th Semester Codes

My 4th-semester coursework and lab programs organized by subject.

## Folders

| Subject | Codes Folder |
| --- | --- |
| Python Programming | [`python/codes/`](./python/codes/) |
| UI/UX Design | [`ui-ux/codes/`](./ui-ux/codes/) |
| Java Programming | [`java/codes/`](./java/codes/) |
| Data Communication and Computer Network | [`dccn/codes/`](./dccn/codes/) |
| Microprocessor Programming (8086) | [`microprocessor/codes/`](./microprocessor/codes/) |

## Running 8086 Assembly (DOSBox + TASM)

With `assembly/TASM-MASTER` mounted as `C:\` and `microprocessor/codes/` mounted as `D:\`:

```bat
tasm /zi HELLO.ASM
tlink /v HELLO.OBJ
HELLO.EXE
```

Use `td HELLO.EXE` to debug in Turbo Debugger. Keep DOS filenames within the 8.3 limit.
