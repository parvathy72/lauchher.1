import re

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

old_interview = r"} else if \(feature === 'interview'\) \{[^\}]*content = `[^`]*`;"

new_interview = """} else if (feature === 'interview') {
      content = `<div class="feature-page"><h2>🎤 friendly interview practice</h2><div class="form-group"><label>Role</label><select id="interviewRole" onchange="generateQuestion()"><option>Product Manager</option><option>UX designer</option><option>Software Engineer</option><option>Marketing Manager</option></select></div><p id="interviewQ"><strong>🌸 Question:</strong> Loading...</p><textarea id="interviewAnswer" rows="4" placeholder="your answer..."></textarea><div style="display:flex; gap:1rem; margin:1rem 0;"><button class="btn-primary" style="width:auto; flex:1;" onclick="generateQuestion()">Next Question ➡️</button><button class="btn-primary" style="width:auto; flex:1; background:linear-gradient(115deg, #d4a5f9, #b47ad0);" onclick="resetInterview()">Restart 🔄</button></div><div style="background:#ffe4f3; padding:1.4rem; border-radius:40px;"><p>💗 <strong>Tips:</strong> Use the STAR method (Situation, Task, Action, Result)</p><p>✨ Focus on your growth and learnings</p><p>🌸 Your career break is a strength, not a gap</p></div></div>`;
      setTimeout(() => generateQuestion(), 100);"""

content = re.sub(old_interview, new_interview, content, flags=re.DOTALL)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Interview section updated successfully!")
