; scene2_recursion_fib/fib.asm
; 递归计算 Fibonacci(40)
; 纯汇编实现，不依赖 libc

global _start

section .data
    n_default   equ 40
    msg_part1   db "Fib(", 0
    msg_part2   db ") = ", 0
    newline     db 10

section .bss
    buffer      resb 32

section .text

_start:
    ; 设置计算数值，默认 40
    mov rdi, n_default

    ; 保存 n 以备后用打印
    mov r15, rdi 

    ; 调用 fib(n)
    call fib
    
    ; 结果在 rax 中，保存到 r14
    mov r14, rax

    ; --- 打印输出逻辑 ---
    
    ; 打印 "Fib("
    mov rax, 1
    mov rdi, 1
    mov rsi, msg_part1
    mov rdx, 4
    syscall

    ; 打印 N (r15)
    mov rax, r15
    call print_number

    ; 打印 ") = "
    mov rax, 1
    mov rdi, 1
    mov rsi, msg_part2
    mov rdx, 4
    syscall

    ; 打印 Result (r14)
    mov rax, r14
    call print_number

    ; 打印换行
    mov rax, 1
    mov rdi, 1
    mov rsi, newline
    mov rdx, 1
    syscall

    ; 退出
    mov rax, 60
    xor rdi, rdi
    syscall

; -----------------------------------
; long fib(long n)
; Input: rdi
; Output: rax
; -----------------------------------
fib:
    cmp rdi, 1
    jle .base_case

    ; 递归步骤: fib(n-1) + fib(n-2)
    push rbx        ; 保存被调用者保存寄存器
    push rdi        ; 保存当前 n

    dec rdi         ; n = n - 1
    call fib        ; rax = fib(n-1)

    mov rbx, rax    ; rbx = fib(n-1)
    
    pop rdi         ; 恢复 n
    sub rdi, 2      ; n = n - 2
    call fib        ; rax = fib(n-2)

    add rax, rbx    ; rax = fib(n-2) + fib(n-1)

    pop rbx         ; 恢复 rbx
    ret

.base_case:
    mov rax, rdi
    ret

; -----------------------------------
; 辅助函数: 打印 rax 中的数字
; -----------------------------------
print_number:
    mov rdi, buffer + 31
    mov byte [rdi], 0
    mov rcx, 10
.itoa_loop:
    xor rdx, rdx
    div rcx
    add dl, '0'
    dec rdi
    mov [rdi], dl
    test rax, rax
    jnz .itoa_loop

    mov rsi, rdi
    lea rdx, [buffer+31]
    sub rdx, rsi
    mov rax, 1
    mov rdi, 1
    syscall
    ret