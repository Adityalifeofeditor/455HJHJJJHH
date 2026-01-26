from flask import Flask, request, render_template_string

app = Flask(__name__)

@app.route('/')
def home():
    # Get real client IP safely
    user_ip = request.remote_addr or request.headers.get('X-Forwarded-For', '127.0.0.1')
    user_ip = user_ip.split(',')[0].strip()  # Handle proxies

    # Demo location & status
    if user_ip in ['127.0.0.1', '::1', 'localhost']:
        location = "LOCALHOST // VOID"
        status = "DEBUG MODE"
    else:
        location = "Guntur, Andhra Pradesh, IN"
        status = "ONLINE"

    html_template = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="theme-color" content="#0a0a0a">
    <title>NEON AUDIO QUEUE // ROOT ACCESS</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Orbitron:wght@500;700;900&family=VT323&display=swap" rel="stylesheet">
    <style>
        * { margin:0; padding:0; box-sizing:border-box; }
        body {
            min-height: 100vh;
            background: #0a0a0a;
            color: #0ff;
            font-family: 'VT323', monospace;
            overflow-x: hidden;
            display: flex;
            flex-direction: column;
            background-image:
                radial-gradient(circle at 10% 20%, rgba(0,255,255,0.1) 0%, transparent 30%),
                radial-gradient(circle at 90% 70%, rgba(0,255,80,0.08) 0%, transparent 40%);
            position: relative;
        }
        body::before {
            content: '';
            position: absolute;
            top: 0; left: 0; right: 0; bottom: 0;
            background: repeating-linear-gradient(
                transparent 0px,
                transparent 2px,
                rgba(0,255,255,0.03) 2px,
                rgba(0,255,255,0.03) 4px
            );
            pointer-events: none;
            animation: scanline 8s linear infinite;
            z-index: 1;
        }

        .container {
            flex: 1;
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
            padding: 2rem 1rem;
            max-width: 1100px;
            margin: 0 auto;
            text-align: center;
            position: relative;
            z-index: 2;
        }

        .title {
            font-family: 'Orbitron', sans-serif;
            font-size: clamp(3.5rem, 15vw, 9rem);
            font-weight: 900;
            color: #00ffff;
            text-shadow: 0 0 15px #00ffff, 0 0 30px #00ffff, 0 0 60px #0088ff;
            animation: neon-glow 2.5s ease-in-out infinite alternate, flicker 6s infinite;
            letter-spacing: 0.2em;
            margin-bottom: 0.5rem;
        }

        .subtitle {
            font-size: clamp(1.5rem, 6vw, 2.8rem);
            color: #00ff41;
            margin-bottom: 2rem;
            text-shadow: 0 0 12px #00ff41;
            letter-spacing: 0.3em;
        }

        .briefing {
            max-width: 720px;
            font-size: clamp(1.15rem, 4vw, 1.35rem);
            line-height: 1.8;
            color: #a0ffdd;
            text-shadow: 0 0 8px #00ff9d;
            margin-bottom: 3rem;
        }

        .feature-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
            gap: 1.5rem;
            margin: 2rem 0;
            width: 100%;
        }

        .feature {
            background: rgba(0, 255, 255, 0.05);
            border: 1px solid rgba(0, 255, 255, 0.2);
            padding: 1.8rem 1.4rem;
            border-radius: 8px;
            transition: all 0.3s cubic-bezier(0.23, 1, 0.32, 1);
            position: relative;
            overflow: hidden;
        }

        .feature:hover {
            border-color: #00ff41;
            box-shadow: 0 0 25px rgba(0,255,65,0.4);
            transform: translateY(-6px) scale(1.02);
        }

        .feature strong {
            color: #00ff41;
            font-size: 1.45rem;
            display: block;
            margin-bottom: 0.8rem;
            text-shadow: 0 0 10px #00ff41;
        }

        .terminal-footer {
            padding: 1rem 2rem;
            background: rgba(0,0,0,0.85);
            border-top: 2px solid #00aaaa;
            color: #00ff9d;
            font-size: 1.25rem;
            text-align: center;
            letter-spacing: 0.15em;
            position: relative;
            z-index: 2;
        }

        .cursor {
            display: inline-block;
            width: 8px;
            height: 1.2em;
            background: #00ff9d;
            vertical-align: middle;
            animation: blink 0.8s step-end infinite;
            margin-left: 4px;
        }

        @keyframes neon-glow { from { text-shadow: 0 0 15px #00ffff, 0 0 35px #00ffff; } to { text-shadow: 0 0 25px #00ffff, 0 0 70px #0088ff; } }
        @keyframes flicker { 0%,100% {opacity:1;} 20%,25% {opacity:0.7;} 50%,55% {opacity:0.85;} }
        @keyframes scanline { 0% {transform: translateY(-100%);} 100% {transform: translateY(400%);} }
        @keyframes blink { 50% {opacity: 0;} }

        @media (max-width: 640px) {
            .container { padding: 1.5rem 1rem; }
            .title { letter-spacing: 0.1em; }
            .feature { padding: 1.5rem 1.2rem; }
            .feature-grid { gap: 1.2rem; }
        }

        @media (max-height: 700px) {
            .title { font-size: clamp(3rem, 12vw, 6rem); }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="title">AUDIO QUEUE</div>
        <div class="subtitle">TELEGRAM BOT // ROOT ACCESS</div>
        
        <div class="briefing">
            Advanced voice channel domination system.<br>
            Smart queuing • Real-time manipulation • Zero-latency callback UI
        </div>

        <div class="feature-grid">
            <div class="feature"><strong>QUEUE ENGINE</strong> Priority + reorder + bulk insert</div>
            <div class="feature"><strong>ADMIN TOOLS</strong> Skip • Clear • Volume • Lockdown</div>
            <div class="feature"><strong>USER CONTROLS</strong> Loop • Shuffle • Per-user volume</div>
            <div class="feature"><strong>CLEAN UI</strong> Inline buttons • No spam • Fast feedback</div>
            <div class="feature"><strong>MODULAR</strong> Easy extensions • State management</div>
            <div class="feature"><strong>AUDIT READY</strong> Stealth logging • Full action history</div>
        </div>
    </div>

    <div class="terminal-footer">
        [NEON SYS] STATUS: {{ status }} │ IP: {{ user_ip }} │ LOC: {{ location }} │ AUTH: GRANTED<span class="cursor"></span>
    </div>

    <script>
        // Optional: subtle click feedback on features
        document.querySelectorAll('.feature').forEach(el => {
            el.addEventListener('click', () => {
                el.style.transition = 'none';
                el.style.transform = 'scale(0.98)';
                setTimeout(() => {
                    el.style.transition = 'all 0.3s';
                    el.style.transform = '';
                }, 80);
            });
        });
    </script>
</body>
</html>"""

    return render_template_string(html_template, 
                                  user_ip=user_ip, 
                                  location=location, 
                                  status=status)

if __name__ == '__main__':
    app.run(debug=True)   # ← Change to False in production
