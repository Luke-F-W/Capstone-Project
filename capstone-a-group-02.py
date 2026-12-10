#!/usr/bin/env python
# coding: utf-8

# # Block 1.2 Maths: Capstone, Project A
# 
# ## Diffie–Hellman key exchange
# 
# **Research question.** How can two parties compute the same shared secret using public information, and why does the order of the chosen base matter?
# 
# The brief, on the capstone page of the course site, is the specification:
# read it first. This notebook gives you the conventions, the function signatures and a
# place for every required section. Fill the cells; you may add cells inside a
# section where you need them, but keep the eight sections and their order.
# 
# Submit this notebook, renamed `capstone-a-group-NN.ipynb` with your
# two-digit Brightspace group number, following the submission checklist in
# the brief. Before submitting, restart the kernel, run every
# cell from the top, and save.
# 
# **Brightspace group number**: 2
# 
# One row per member (3 or 4). Delete the unused row in a group of three.
# 
# | Name | Student ID |
# |---|---|
# | Charles Duffy | 26432684 |
# | Luke Walsh | 26403056 |
# | Anastasia Currie | 26442353 |
# | Eóin Moore | 26454149 |

# ## 1. Mathematical background and reading
# 
# Find at least two credible sources, and list them in section 6. In your own words, explain:
# 
# - the **multiplicative order** of an element modulo a prime: the smallest
#   positive integer $r$ with $g^r \equiv 1 \pmod p$
# - the assumptions it needs (what must be true of $g$ and $p$ for the order to exist)
# - its role in the exchange
# - a limitation or consequence
# 
# A few paragraphs are enough. This is not a literature review.

# **The concept and its definition**:
# 
# YOUR ANSWER HERE

# **Its assumptions**:
# 
# YOUR ANSWER HERE

# **Its role in the implementation**:
# 
# YOUR ANSWER HERE

# **A limitation or consequence**:
# 
# YOUR ANSWER HERE

# ## 2. Worked example
# 
# By hand (a calculator for single multiplications is fine), choose a small
# prime, base and two private exponents. You may use the supplied prime and
# bases. Show enough intermediate modular-exponentiation steps to verify the two
# public values $A$, $B$ and the shared value $s_A = s_B$; you need not record
# every multiplication. Then find the order of your base by listing its powers.

# **Worked example**:
# 
# YOUR ANSWER HERE

# ## 3. Implementation
# 
# The public parameters. Do not change them.

# In[1]:


P = 23
BASES = (5, 22)
EXPONENTS = range(1, P)  # the private exponents a, b are in {1, ..., 22}


# **Fast modular exponentiation.** Return $g^e \bmod p$ by repeated squaring,
# reducing modulo $p$ after every multiplication. You may adapt your Lab 08
# function. Do not use `pow(g, e, p)` here; use it to check this function.

# In[2]:


def fast_pow(g, e, p):
    """g**e mod p by repeated squaring, for e >= 0 and p >= 1."""
    x, y, z = g % p, 1, e
    while z > 0:
        if z % 2 == 0:
            x, y, z = x * x % p, y, z // 2
        else:
            x, y, z = x * x % p, x * y % p, (z - 1) // 2
    return y


# **The exchange.** Each party publishes $A = g^a \bmod p$ and $B = g^b \bmod p$,
# then computes $s_A = B^a \bmod p$ and $s_B = A^b \bmod p$.

# In[3]:


def exchange(g, p, a, b):
    """Return (A, B, s_A, s_B) for base g, prime p and private exponents a, b."""
    A = fast_pow(g, a, p)
    B = fast_pow(g, b, p)
    s_A = fast_pow(B, a, p)
    s_B = fast_pow(A, b, p)
    return (A, B, s_A, s_B)


# In[4]:


# Several exchanges. Add your own.
for g in BASES:
    for a, b in [(6, 15), (13, 4), (22, 9)]:
        print(
            f"g={g:2}  a={a:2}  b={b:2}  ->  (A, B, s_A, s_B) = {exchange(g, P, a, b)}"
        )


# **Order.** Return the smallest positive $r$ with $g^r \equiv 1 \pmod p$.

# In[5]:


def order(g, p):
    """The multiplicative order of g modulo the prime p, for g not divisible by p."""
    for i in range(2, 1001):
        if fast_pow(g, i, p) == 1 % p:
            return i
    return -1


# **Exhaustive search.** Return **every** exponent $a$ in `EXPONENTS` with
# $g^a \equiv A \pmod p$, in increasing order.

# In[6]:


def matching_exponents(g, p, A, exponents=EXPONENTS):
    """All a in exponents with g**a % p == A, in increasing order."""
    works = []

    for a in exponents:
        if fast_pow(g, a, p) == A % p:
            works.append(a)
    return works


# ## 4. Mathematical justification
# 
# Answer in full sentences, with the notation in the brief. Say where each
# hypothesis is used.
# 
# 1. Prove that $(g^a)^b \equiv (g^b)^a \pmod p$, so $s_A = s_B$.
# 2. State the orders of the two supplied bases and how you know them (for a
#    specific base, a complete listing of its powers is an acceptable proof). Prove
#    that if $r$ is the order of $g$, then for every integer $k \ge 0$,
#    $g^k \equiv 1 \pmod p$ if and only if $r \mid k$. (Hint: write $k = qr + t$
#    with $0 \le t < r$.)
# 3. Deduce when two exponents give the same public value, and so how many
#    distinct public values each supplied base can produce.

# **1. Why both parties obtain the same value**:
# 
# YOUR ANSWER HERE

# **2. The orders, and the divisibility proof**:
# 
# YOUR ANSWER HERE

# **3. Equal public values, and how many there are**:
# 
# YOUR ANSWER HERE

# ## 5. Verification and limitations
# 
# Write tests that establish your implementation is correct over the stated
# domain, not only on examples: what does each test show, and why is the domain
# small enough to test completely? Then investigate the limitation:
# 
# - for a public value $A$, find all matching exponents with your search
# - explain why different exponents can give the same public value
# - check whether **any** matching exponent, used with $B$, gives the shared value, and explain why
# - explain why a small-order base is undesirable, and why this toy experiment
#   does not establish real-world security: exhaustive checks of small
#   parameters say nothing about security for general parameters

# In[7]:


# Your tests and investigation.


# **What the tests establish, and what they do not**:
# 
# YOUR ANSWER HERE

# **The limitation investigated**:
# 
# YOUR ANSWER HERE

# ## 6. References
# 
# List every source you used, including the two or more credible sources you
# found. For each: author,
# title, year, and the section or page you used.

# **References**:
# 
# YOUR ANSWER HERE

# ## 7. AI-use statement
# 
# Answer all five. A concise account is enough; transcripts are not required.
# Where AI was used, say what it contributed and how you checked it. If your
# group did not use generative AI, write "None" for the first question and
# "Not applicable" for the remaining four.

# **1. Which AI tools did you use, if any?**:
# 
# YOUR ANSWER HERE

# **2. What did you use them for?**:
# 
# YOUR ANSWER HERE

# **3. Which parts of the submission were materially assisted or generated by AI?**:
# 
# YOUR ANSWER HERE

# **4. How did you check the correctness of that work?**:
# 
# YOUR ANSWER HERE

# **5. Did you identify and correct any incorrect or unsuitable suggestions? Give an example if so**:
# 
# YOUR ANSWER HERE

# ## 8. Group contribution statement
# 
# One row per member. Record both what each person led and what each person
# checked or reviewed. Every member must be able to explain all of the
# notebook, not only their own rows. The table is evidence for questioning and
# for reviewing grades; it does not divide the marks. Delete the unused row in
# a group of three.
# 
# | Member | Led | Checked or reviewed |
# |---|---|---|
# | | | |
# | | | |
# | | | |
# | | | |
# 
# **Agreed by all members** (type each name): YOUR ANSWER HERE
