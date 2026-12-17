"""Write the Node CSV-dedupe program judged as this entry's text.

The program is a single pass: read once, split once, one Set lookup
per row (size trick, no has+add pair), join once. Header printed
once unchanged, first occurrence of each exact duplicate data row
kept in original order, one trailing empty line ignored, every
output line newline-terminated.

Revision: the output name is now built with slice(0, -3) instead of
a regex replace (input names end in .in by spec), and the loop
caches lines.length, trimming per-iteration property lookups in
the hot path without changing semantics.
"""

import os

PROGRAM = """import {readdirSync,readFileSync,writeFileSync,mkdirSync} from 'node:fs';
// Dedupe /input/<id>.in to /output/<id>.out (or one file named in argv).
mkdirSync('/output',{recursive:true});
const files=process.argv[2]?[process.argv[2]]:readdirSync('/input').filter(f=>f.endsWith('.in'));
for(const f of files){
  const lines=readFileSync('/input/'+f,'utf8').split('\\n');
  if(lines.at(-1)==='')lines.pop(); // ignore single trailing empty line
  const seen=new Set(),out=lines.length?[lines[0]]:[]; // header once, unchanged
  for(let i=1,L=lines.length;i<L;i++){
    const row=lines[i],n=seen.size;
    seen.add(row);
    if(seen.size>n)out.push(row); // first occurrence only, order kept
  }
  writeFileSync('/output/'+f.slice(0,-3)+'.out',out.length?out.join('\\n')+'\\n':'');
}
"""


def main() -> None:
    assert 1 <= len(PROGRAM) <= 1000
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PROGRAM)


if __name__ == "__main__":
    main()
