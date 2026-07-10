// ===================================================
// 共通ユーティリティ
// ===================================================

/**
 * フラッシュメッセージを3秒後に自動で消す
 */
document.addEventListener("DOMContentLoaded", () => {
    const flashes = document.querySelectorAll(".flash");
    flashes.forEach((flash) => {
        setTimeout(() => {
            flash.style.transition = "opacity 0.5s";
            flash.style.opacity = "0";
            setTimeout(() => flash.remove(), 500);
        }, 3000);
    });
});

/**
 * チャット画面から部屋作成画面へ
 */

function openModal() {
    document.getElementById('createRoomModal').style.display = 'flex';
}

function closeModal() {
    document.getElementById('createRoomModal').style.display = 'none';
}

/**
 * 一致ゲーム　問題回答から結果画面へ
 */
function showResult() {
            document.getElementById('resultModal').style.display = 'flex';
        }
        function closeResultModal() {
            document.getElementById('resultModal').style.display = 'none';
        }

// ==========================================
// ハンバーガーメニューの開閉処理
// ==========================================
function toggleMenu() {
    var menu = document.getElementById("dropdownMenu");
    menu.classList.toggle("show");
}

// メニュー以外の場所をクリック時に自動でメニューを閉じる
window.onclick = function(event) {
    if (!event.target.matches('.hamburger-btn')) {
        var menus = document.getElementsByClassName("menu-content");
        for (var i = 0; i < menus.length; i++) {
            var openMenu = menus[i];
            if (openMenu.classList.contains('show')) {
                openMenu.classList.remove('show');
            }
        }
    }
}

// ==========================================
// 部屋の詳細確認モーダルの開閉処理
// ==========================================
function openRoomDetailsModal() {
    document.getElementById("roomDetailsModal").style.display = "flex";
    
    // ハンバーガーメニューを開いたままにしないよう、メニューを閉じる
    var menu = document.getElementById("dropdownMenu");
    if (menu.classList.contains('show')) {
        menu.classList.remove('show');
    }
}

function closeRoomDetailsModal() {
    document.getElementById("roomDetailsModal").style.display = "none";
}

// ==========================================
// 📱 スマホ用：部屋一覧の開閉アニメーション
// ==========================================
function toggleRoomBar() {
    var roomBar = document.querySelector('.room_bar');
    var btn = document.getElementById('mobileRoomBtn');
    
    roomBar.classList.toggle('is-active');
    if (roomBar.classList.contains('is-active')) {
        btn.innerHTML = '× 閉じる';
        btn.style.backgroundColor = '#666'; 
    } else {
        btn.innerHTML = '☰ 部屋一覧';
        btn.style.backgroundColor = '#3493ff'; 
    }
}