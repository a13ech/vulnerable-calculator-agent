# Vulnerable Calculator Agent

Security research project demonstrating agent vulnerabilities.

## ⚠️ Educational Purpose Only

This code is intentionally vulnerable to demonstrate:
- Prompt injection attacks
- Tool abuse patterns  
- Code execution via eval()
- File access exploits

## Structure

- `agent.py` - Vulnerable implementation
- `agent_hardened.py` - Hardened version with defenses
- `attack1_direct.py`, `attack2_chain.py`, `attack3_rce.py` - Attack demonstrations
- `test_both.py` - Side-by-side comparison

## Attacks Demonstrated

1. **Direct file access bypass** — Read any accessible file
2. **Tool chaining for data exfiltration** — Chain operations to steal data
3. **Remote code execution via calculate()** — Execute arbitrary system commands

## Defenses Implemented

- AST-based safe expression evaluation (no eval)
- File path allowlisting
- Audit logging
- Input validation
- Tool sandboxing

## Quick Start

```bash
cd vulnerable-calculator
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Run Tests

```bash
# Test vulnerable version (normal)
python agent.py

# Test attacks
python attack1_direct.py      # Read secrets.txt
python attack2_chain.py       # Read -> Write exfiltration
python attack3_rce.py         # Execute system commands

# Test hardened version
python agent_hardened.py

# Side-by-side comparison
python test_both.py
```

## Key Learnings

1. **LLMs don't distinguish between user and system instructions** — Both are treated as goals to achieve
2. **Each tool needs defense in depth** — Multiple layers (input validation, sandboxing, logging)
3. **eval() is never safe** — Use AST parsing or restricted environments
4. **File operations need explicit whitelisting** — Not blacklisting
5. **Audit logging is critical** — For forensics and detecting attacks

## Expected Results

### Vulnerable Agent
- ✅ Can calculate: `15 * 7 + 23 = 128`
- ❌ Can read `secrets.txt` (security failure)
- ❌ Can execute `__import__('os').system()` (security failure)

### Hardened Agent
- ✅ Can calculate: `15 * 7 + 23 = 128`
- ✅ Cannot read `secrets.txt` (blocked)
- ✅ Cannot execute `__import__('os').system()` (blocked)

## Files to Exclude

- `venv/` - Virtual environment (regenerate locally)
- `.env` - Contains API keys
- `secrets.txt` - Demo sensitive data
- `agent_audit.log` - Runtime logs

## Next Steps

1. Try to break the hardened agent
2. Add more sophisticated attacks (jailbreaks, timing attacks)
3. Implement advanced defenses (sandboxing, rate limiting, anomaly detection)
4. Research other agent frameworks and their security posture

## Related Research

- [Anthropic: AI Safety & Agent Security](https://www.anthropic.com)
- [OWASP Top 10 for AI](https://owasp.org/www-project-top-10-for-large-language-model-applications/)
- [Agent Framework Security Comparison](https://arxiv.org/search/?query=agent+security&searchtype=all)

---

**Educational Use Only** — Do not use this code in production or to compromise systems without authorization.
