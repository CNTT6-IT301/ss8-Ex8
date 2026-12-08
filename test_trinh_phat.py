from trinh_phat import Player


def tao_player(codes):
    player = Player()
    for code in codes:
        player.add_last(code)
    return player


def test_play_first():
    player = tao_player(["ZM001", "ZM002", "ZM003"])
    assert player.play_first() == "Đang phát: ZM001"
    assert player.current.value == "ZM001"


def test_next_song_den_bai_cuoi():
    player = tao_player(["ZM001", "ZM002", "ZM003"])
    player.play_first()
    assert player.next_song() == "Đang phát: ZM002"
    assert player.next_song() == "Đang phát: ZM003"
    assert player.next_song() == "Đã ở bài cuối, không thể chuyển tiếp."
    assert player.next_song() == "Đã ở bài cuối, không thể chuyển tiếp."
    assert player.current.value == "ZM003"


def test_prev_song_ve_bai_dau():
    player = tao_player(["ZM001", "ZM002", "ZM003"])
    player.play_first()
    player.next_song()
    assert player.prev_song() == "Đang phát: ZM001"
    assert player.prev_song() == "Đã ở bài đầu, không thể lùi."
    assert player.current.value == "ZM001"


def test_chua_phat_bai_nao():
    player = tao_player(["ZM001", "ZM002"])
    assert player.next_song() == "Chưa phát bài nào."
    assert player.prev_song() == "Chưa phát bài nào."
    assert player.current is None


def test_danh_sach_trong():
    player = Player()
    assert player.play_first() == "Danh sách phát đang trống."
    assert player.current is None
