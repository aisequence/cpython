#!/usr/bin/env python3
import dis

# Hello, World! program
code = '''
print("Hello, World!")
'''

# Compile and disassemble
compiled = compile(code, '<string>', 'exec')
print("=== Hello, World! Bytecode ===")
dis.dis(compiled)

print("\n=== Detailed Analysis ===")
print("Bytecode instructions:")
for i, instruction in enumerate(dis.get_instructions(compiled)):
    arg_str = str(instruction.arg) if instruction.arg is not None else "None"
    argval_str = str(instruction.argval) if instruction.argval is not None else "None"
    print(f"{i:2d}: {instruction.opname:20s} {arg_str:4s} ({argval_str})")