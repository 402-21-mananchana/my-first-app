<!DOCTYPE html>
<html lang="th">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>เกมจับคู่สูตรเรขาคณิตวิเคราะห์ ม.4</title>
    <!-- นำเข้า MathJax เพื่อแสดงผลสูตรคณิตศาสตร์ให้สวยงาม -->
    <script>
        window.MathJax = {
            tex: { inlineMath: [['$', '$'], ['\\(', '\\)']] },
            svg: { fontCache: 'global' }
        };
    </script>
    <script id="MathJax-script" async src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js"></script>
    <!-- นำเข้า Canvas Confetti สำหรับเอฟเฟกต์พลุ -->
    <script src="https://cdn.jsdelivr.net/npm/canvas-confetti@1.6.0/dist/confetti.browser.min.js"></script>
    <link href="https://fonts.googleapis.com/css2?family=Sarabun:wght@400;600;700&display=swap" rel="stylesheet">

    <style>
        body {
            font-family: 'Sarabun', sans-serif;
            background: linear-gradient(135deg, #eef2f3 0%, #8e9eab 100%);
            min-height: 100vh;
            margin: 0;
            padding: 20px;
            display: flex;
            flex-direction: column;
            align-items: center;
            box-sizing: border-box;
        }

        h1 {
            color: #1e293b;
            text-align: center;
            margin-bottom: 5px;
            font-size: clamp(1.5rem, 4vw, 2.2rem);
        }

        .subtitle {
            color: #475569;
            margin-bottom: 20px;
            text-align: center;
        }

        .stats-bar {
            display: flex;
            gap: 20px;
            background: white;
            padding: 10px 25px;
            border-radius: 50px;
            box-shadow: 0 4px 10px rgba(0,0,0,0.1);
            margin-bottom: 25px;
            font-weight: 600;
            color: #334155;
        }

        .game-container {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 30px;
            width: 100%;
            max-width: 900px;
        }

        .column {
            display: flex;
            flex-direction: column;
            gap: 12px;
        }

        .column-title {
            text-align: center;
            font-weight: 700;
            font-size: 1.2rem;
            color: #1e293b;
            background: rgba(255, 255, 255, 0.7);
            padding: 8px;
            border-radius: 8px;
            margin-bottom: 5px;
        }

        .card {
            background-color: #ffffff;
            border: 2px solid #cbd5e1;
            border-radius: 12px;
            padding: 15px 20px;
            min-height: 65px;
            display: flex;
            align-items: center;
            justify-content: center;
            text-align: center;
            font-size: 1.1rem;
            font-weight: 600;
            color: #1e293b;
            cursor: pointer;
            user-select: none;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.05);
            transition: all 0.25s ease;
        }

        .card:hover:not(.matched):not(.wrong) {
            border-color: #3b82f6;
            transform: translateY(-2px);
            box-shadow: 0 6px 12px rgba(59, 130, 246, 0.15);
        }

        /* สถานะเมื่อถูกเลือก */
        .card.selected {
            background-color: #eff6ff;
            border-color: #2563eb;
            color: #1d4ed8;
            box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.25);
        }

        /* สถานะเมื่อจับคู่ผิด (ขึ้นสีแดง + สั่น) */
        .card.wrong {
            background-color: #fef2f2 !important;
            border-color: #ef4444 !important;
            color: #b91c1c !important;
            animation: shake 0.4s ease-in-out;
        }

        /* สถานะเมื่อจับคู่ถูก (ค่อยๆ จางหายไป แต่ยังคงพื้นที่ไว้ไม่ให้การ์ดอื่นกระโดด) */
        .card.matched {
            background-color: #dcfce7;
            border-color: #22c55e;
            color: #15803d;
            opacity: 0;
            transform: scale(0.85);
            pointer-events: none;
            transition: opacity 0.5s ease 0.2s, transform 0.5s ease 0.2s, background-color 0.2s;
        }

        @keyframes shake {
            0%, 100% { transform: translateX(0); }
            20% { transform: translateX(-8px); }
            40% { transform: translateX(8px); }
            60% { transform: translateX(-6px); }
            80% { transform: translateX(6px); }
        }

        #restart-btn {
            margin-top: 30px;
            padding: 12px 30px;
            font-family: 'Sarabun', sans-serif;
            font-size: 1.1rem;
            font-weight: 700;
            background-color: #2563eb;
            color: white;
            border: none;
            border-radius: 10px;
            cursor: pointer;
            box-shadow: 0 4px 10px rgba(37, 99, 235, 0.3);
            transition: background-color 0.2s, transform 0.1s;
        }

        #restart-btn:hover {
            background-color: #1d4ed8;
        }

        #restart-btn:active {
            transform: scale(0.97);
        }

        /* หน้าต่างแจ้งเตือนเมื่อชนะ */
        #win-message {
            display: none;
            text-align: center;
            background: white;
            padding: 30px;
            border-radius: 16px;
            box-shadow: 0 10px 25px rgba(0,0,0,0.15);
            margin-top: 20px;
        }

        @media (max-width: 650px) {
            .game-container {
                gap: 12px;
            }
            .card {
                padding: 10px;
                font-size: 0.95rem;
                min-height: 75px;
            }
        }
    </style>
</head>
<body>

    <h1>📐 จับคู่สูตรเรขาคณิตวิเคราะห์ ม.4</h1>
    <div class="subtitle">คลิกเลือก <b>ชื่อสูตร (ฝั่งซ้าย)</b> คู่กับ <b>สมการ/สูตร (ฝั่งขวา)</b> ให้ถูกต้อง</div>

    <div class="stats-bar">
        <div>จับคู่สำเร็จ: <span id="score">0</span> / <span id="total">0</span></div>
        <div>ตอบผิด: <span id="mistakes" style="color: #ef4444;">0</span> ครั้ง</div>
    </div>

    <div class="game-container" id="game-board">
        <div class="column" id="left-col">
            <div class="column-title">ชื่อสูตร</div>
            <!-- การ์ดฝั่งซ้ายจะถูกสร้างด้วย JS -->
        </div>
        <div class="column" id="right-col">
            <div class="column-title">สูตรคณิตศาสตร์</div>
            <!-- การ์ดฝั่งขวาจะถูกสร้างด้วย JS -->
        </div>
    </div>

    <div id="win-message">
        <h2 style="color: #16a34a; margin-top: 0;">🎉 ยอดเยี่ยมมาก! คุณจำสูตรได้ครบทั้งหมดแล้ว</h2>
        <p id="final-stats" style="font-size: 1.1rem; color: #334155;"></p>
    </div>

    <button id="restart-btn" onclick="initGame()">เริ่มเล่นใหม่ / สลับโจทย์</button>

    <script>
        // คลังข้อมูลสูตรเรขาคณิตวิเคราะห์ ม.4 (สามารถเพิ่ม-ลดได้ตามต้องการ)
        const formulasData = [
            { id: 1, name: "ระยะห่างระหว่างจุด 2 จุด", formula: "$d = \\sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2}$" },
            { id: 2, name: "จุดกึ่งกลางระหว่างจุด 2 จุด", formula: "$\\left( \\frac{x_1 + x_2}{2}, \\frac{y_1 + y_2}{2} \\right)$" },
            { id: 3, name: "ความชันของเส้นตรง ($m$)", formula: "$m = \\frac{y_2 - y_1}{x_2 - x_1}$" },
            { id: 4, name: "ความชันจากรูปทั่วไป $Ax+By+C=0$", formula: "$m = -\\frac{A}{B}$" },
            { id: 5, name: "เส้นตรง 2 เส้นตั้งฉากกัน", formula: "$m_1 \\cdot m_2 = -1$" },
            { id: 6, name: "สมการเส้นตรง (รู้จุดและความชัน)", formula: "$y - y_1 = m(x - x_1)$" },
            { id: 7, name: "ระยะห่างระหว่างจุดกับเส้นตรง", formula: "$d = \\frac{|Ax_1 + By_1 + C|}{\\sqrt{A^2 + B^2}}$" },
            { id: 8, name: "ระยะห่างระหว่างเส้นคู่ขนาน", formula: "$d = \\frac{|C_1 - C_2|}{\\sqrt{A^2 + B^2}}$" }
        ];

        let selectedLeft = null;
        let selectedRight = null;
        let matchedPairs = 0;
        let mistakes = 0;
        let isProcessing = false;

        const leftCol = document.getElementById('left-col');
        const rightCol = document.getElementById('right-col');
        const scoreEl = document.getElementById('score');
        const totalEl = document.getElementById('total');
        const mistakesEl = document.getElementById('mistakes');
        const winMessage = document.getElementById('win-message');
        const gameBoard = document.getElementById('game-board');

        // ฟังก์ชันสลับตำแหน่งอาร์เรย์ (Fisher-Yates Shuffle)
        function shuffle(array) {
            const arr = [...array];
            for (let i = arr.length - 1; i > 0; i--) {
                const j = Math.floor(Math.random() * (i + 1));
                [arr[i], arr[j]] = [arr[j], arr[i]];
            }
            return arr;
        }

        // เริ่มต้นหรือรีเซ็ตเกม
        function initGame() {
            selectedLeft = null;
            selectedRight = null;
            matchedPairs = 0;
            mistakes = 0;
            isProcessing = false;

            scoreEl.innerText = matchedPairs;
            totalEl.innerText = formulasData.length;
            mistakesEl.innerText = mistakes;
            winMessage.style.display = 'none';
            gameBoard.style.display = 'grid';

            // ล้างการ์ดเก่า (คงหัวข้อคอลัมน์ไว้)
            leftCol.innerHTML = '<div class="column-title">ชื่อสูตร</div>';
            rightCol.innerHTML = '<div class="column-title">สูตรคณิตศาสตร์</div>';

            // สุ่มลำดับฝั่งซ้ายและฝั่งขวาแยกกัน
            const shuffledLeft = shuffle(formulasData);
            const shuffledRight = shuffle(formulasData);

            // สร้างการ์ดฝั่งซ้าย (ชื่อสูตร)
            shuffledLeft.forEach(item => {
                const card = document.createElement('div');
                card.className = 'card';
                card.dataset.id = item.id;
                card.dataset.side = 'left';
                card.innerHTML = item.name;
                card.addEventListener('click', () => handleCardClick(card));
                leftCol.appendChild(card);
            });

            // สร้างการ์ดฝั่งขวา (สูตรคณิตศาสตร์)
            shuffledRight.forEach(item => {
                const card = document.createElement('div');
                card.className = 'card';
                card.dataset.id = item.id;
                card.dataset.side = 'right';
                card.innerHTML = item.formula;
                card.addEventListener('click', () => handleCardClick(card));
                rightCol.appendChild(card);
            });

            // สั่งให้ MathJax แปลงสัญลักษณ์คณิตศาสตร์ใหม่ทุกครั้งที่สร้างการ์ด
            if (window.MathJax && MathJax.typesetPromise) {
                MathJax.typesetPromise();
            }
        }

        // จัดการเมื่อคลิกการ์ด
        function handleCardClick(card) {
            if (isProcessing || card.classList.contains('matched') || card.classList.contains('wrong')) {
                return;
            }

            const side = card.dataset.side;

            if (side === 'left') {
                // ถ้าคลิกใบเดิมซ้ำ ให้ยกเลิกการเลือก
                if (selectedLeft === card) {
                    card.classList.remove('selected');
                    selectedLeft = null;
                    return;
                }
                if (selectedLeft) selectedLeft.classList.remove('selected');
                selectedLeft = card;
                card.classList.add('selected');
            } else {
                if (selectedRight === card) {
                    card.classList.remove('selected');
                    selectedRight = null;
                    return;
                }
                if (selectedRight) selectedRight.classList.remove('selected');
                selectedRight = card;
                card.classList.add('selected');
            }

            // หากเลือกครบทั้งฝั่งซ้ายและขวาแล้ว ให้ตรวจสอบคำตอบ
            if (selectedLeft && selectedRight) {
                checkMatch();
            }
        }

        // ตรวจสอบการจับคู่
        function checkMatch() {
            isProcessing = true;
            const leftCard = selectedLeft;
            const rightCard = selectedRight;

            if (leftCard.dataset.id === rightCard.dataset.id) {
                // จับคู่ถูกต้อง!
                leftCard.classList.remove('selected');
                rightCard.classList.remove('selected');
                leftCard.classList.add('matched');
                rightCard.classList.add('matched');

                // ยิงพลุตรงตำแหน่งการ์ดทั้งสองใบ
                triggerFireworks(leftCard);
                triggerFireworks(rightCard);

                matchedPairs++;
                scoreEl.innerText = matchedPairs;

                resetSelection();

                // เช็กว่าชนะหรือยัง
                if (matchedPairs === formulasData.length) {
                    setTimeout(() => {
                        gameBoard.style.display = 'none';
                        winMessage.style.display = 'block';
                        document.getElementById('final-stats').innerText = 
                            `คุณจับคู่ครบทั้ง ${formulasData.length} สูตร โดยตอบผิดไปทั้งหมด ${mistakes} ครั้ง`;
                        // พลุฉลองใหญ่ตอนชนะ
                        confetti({ particleCount: 150, spread: 80, origin: { y: 0.6 } });
                    }, 800);
                }
            } else {
                // จับคู่ผิด! ขึ้นสีแดงและสั่น
                mistakes++;
                mistakesEl.innerText = mistakes;

                leftCard.classList.remove('selected');
                rightCard.classList.remove('selected');
                leftCard.classList.add('wrong');
                rightCard.classList.add('wrong');

                // คืนค่ากลับเป็นปกติหลังจาก 600ms
                setTimeout(() => {
                    leftCard.classList.remove('wrong');
                    rightCard.classList.remove('wrong');
                    resetSelection();
                }, 600);
            }
        }

        function resetSelection() {
            selectedLeft = null;
            selectedRight = null;
            isProcessing = false;
        }

        // ฟังก์ชันสร้างเอฟเฟกต์พลุตรงตำแหน่งการ์ดที่คลิกถูก
        function triggerFireworks(element) {
            const rect = element.getBoundingClientRect();
            const x = (rect.left + rect.width / 2) / window.innerWidth;
            const y = (rect.top + rect.height / 2) / window.innerHeight;

            confetti({
                particleCount: 45,
                spread: 60,
                startVelocity: 25,
                origin: { x: x, y: y },
                colors: ['#22c55e', '#3b82f6', '#eab308', '#ec4899']
            });
        }

        // เริ่มเกมเมื่อโหลดหน้าเว็บเสร็จ
        window.addEventListener('DOMContentLoaded', initGame);
    </script>
</body>
</html>
