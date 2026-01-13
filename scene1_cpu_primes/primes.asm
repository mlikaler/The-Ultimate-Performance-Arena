; scene1_cpu_primes/primes.asm
; 纯汇编实现 Sieve of Eratosthenes (Linux x86_64)
; 不依赖 C 标准库，直接使用 syscall

global _start

section .data
    limit       equ 10000000
    msg_prefix  db "Primes found: ", 0
    newline     db 10

section .bss
    ; 预留一个缓冲区用于将数字转换为字符串打印
    buffer      resb 32

section .text

_start:
    ; ==========================================
    ; 1. 分配内存 (sys_mmap)
    ; size = LIMIT + 1 bytes
    ; ==========================================
    mov rax, 9          ; sys_mmap
    mov rdi, 0          ; addr = NULL
    mov rsi, limit + 1  ; length
    mov rdx, 3          ; prot = PROT_READ | PROT_WRITE
    mov r10, 34         ; flags = MAP_PRIVATE | MAP_ANONYMOUS
    mov r8, -1          ; fd
    mov r9, 0           ; offset
    syscall

    test rax, rax       ; check if mmap failed
    js .exit_error
    mov r12, rax        ; r12 保存数组基地址 (pointer to sieve)

    ; ==========================================
    ; 2. 初始化数组
    ; 将所有字节设为 1 (true)
    ; ==========================================
    mov rdi, r12
    mov rcx, limit + 1
    mov al, 1
    rep stosb           ; memset(r12, 1, limit+1)

    ; sieve[0] = 0, sieve[1] = 0
    mov byte [r12], 0
    mov byte [r12 + 1], 0

    ; ==========================================
    ; 3. 筛选逻辑
    ; ==========================================
    mov rbx, 2          ; rbx = i (current prime candidate)

.outer_loop:
    ; if (i * i > limit) break
    mov rax, rbx
    mul rbx             ; rax = i * i
    cmp rax, limit
    ja .count_primes    ; 超过 sqrt(limit)，停止筛选

    ; if (sieve[i] == 0) continue
    cmp byte [r12 + rbx], 0
    je .next_outer

    ; 内层循环: j = i * i
    mov r13, rax        ; r13 = j

.inner_loop:
    cmp r13, limit
    ja .next_outer      ; if j > limit, break inner

    mov byte [r12 + r13], 0 ; sieve[j] = 0
    add r13, rbx        ; j += i
    jmp .inner_loop

.next_outer:
    inc rbx
    jmp .outer_loop

    ; ==========================================
    ; 4. 统计结果
    ; ==========================================
.count_primes:
    xor r14, r14        ; r14 = count
    xor rbx, rbx        ; rbx = index

.count_loop:
    cmp rbx, limit
    ja .print_result

    cmp byte [r12 + rbx], 1
    jne .next_count
    inc r14             ; count++

.next_count:
    inc rbx
    jmp .count_loop

    ; ==========================================
    ; 5. 打印结果 (Int -> String -> Stdout)
    ; ==========================================
.print_result:
    ; 打印前缀
    mov rax, 1
    mov rdi, 1
    mov rsi, msg_prefix
    mov rdx, 14
    syscall

    ; 将 r14 (count) 转换为字符串
    mov rax, r14
    mov rdi, buffer + 31 ; 指向 buffer 末尾
    mov byte [rdi], 0    ; 字符串结束符 (虽不需要打印)
    mov rcx, 10          ; 除数

.itoa_loop:
    xor rdx, rdx
    div rcx              ; rax / 10, rem in rdx
    add dl, '0'
    dec rdi
    mov [rdi], dl
    test rax, rax
    jnz .itoa_loop

    ; 计算长度
    mov rsi, rdi         ; 字符串起始地址
    lea rdx, [buffer+31]
    sub rdx, rsi         ; 长度

    ; 打印数字
    mov rax, 1           ; sys_write
    mov rdi, 1           ; stdout
    syscall

    ; 打印换行
    mov rax, 1
    mov rdi, 1
    mov rsi, newline
    mov rdx, 1
    syscall

    ; ==========================================
    ; 6. 退出
    ; ==========================================
    mov rax, 60          ; sys_exit
    xor rdi, rdi         ; status 0
    syscall

.exit_error:
    mov rax, 60
    mov rdi, 1
    syscall