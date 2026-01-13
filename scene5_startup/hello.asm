; scene5_startup/hello.asm
; 直接使用 Linux Syscalls (Write, Exit)
; 无 libc 依赖

global _start

section .data
    msg db "Hello, World!", 10  ; 10 = \n
    len equ $ - msg

section .text

_start:
    ; sys_write(1, msg, len)
    mov rax, 1       ; syscall number for sys_write
    mov rdi, 1       ; file descriptor 1 (stdout)
    mov rsi, msg     ; pointer to buffer
    mov rdx, len     ; buffer length
    syscall

    ; sys_exit(0)
    mov rax, 60      ; syscall number for sys_exit
    xor rdi, rdi     ; exit code 0
    syscall