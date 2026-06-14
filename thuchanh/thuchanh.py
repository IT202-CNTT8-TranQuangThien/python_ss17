from sys import flags

current_playlist = []
def display_menu(title, title_width, *options):
    header = f'{title}'.center(title_width, '=')
    menu = ''
    for index, option in enumerate(options, 1):
        menu += f'{index}. {option} \n'
    menu_footer = '=' * len(header)
    print(f'{header}\n{menu}{menu_footer}')
while True:
    display_menu(' HỆ THỐNG QUẢN LÝ PLAYLIST', 50,
                 "Thêm bài hát mới & Phân tích dữ liệu",
                 "Quản lý danh sách phát",
                 "Tìm kiếm và thay thế tên bài hát",
                 "Sắp xếp danh sách phát",
                 "Thoát chương trình")

    choice = input('Chọn chức năng (1-5): ')
    match choice:
        case "1":
            print('-- THEM BAI HAT MOI __')
            song_title = input('Nhap ten bai hat: ').strip().title()
            artist_name = input('Nhap ten nghe si: ').strip().upper()
            genres_string = input('Nhap danh sach the loai, cach nhau boi dau phay: ')

            # result_genres_string = genres_string.split(",")
            result_genres_string = [genre.strip() for genre in genres_string.split(",") if genre.strip()]
            result = " - ".join([song_title, artist_name])
            # in ra
            print('Thong tin bai hat sau khi chuan hoa:')
            print(f'Ten bai hat: {song_title}')
            print(f'NGHE SI: {artist_name}')
            print(f'Danh sach the loai: {result_genres_string}')
            print(f'Đã thêm bài hát vào Playlist: {result}')
            print(f'So luong the loai: {len(result_genres_string)}')
            # thêm vào mảng
            current_playlist.append(result)
            print(f'Đã thêm bài hát vào Playlist: {result}')

        case "2":

            while True:
                display_menu(' QUẢN LÍ DANH SÁCH PHÁT ', 50,
                             'Chèn bài hát vào vị trí bất kỳ',
                             'Xóa bài hát theo tên chính xác',
                             'Xóa bài hát cuối cùng',
                             'Xem Playlist',
                             'Quay lại menu chính')
                choice_case_2 = input('Chọn chức năng con (1-5): ')
                match choice_case_2:
                    case "1":
                        print('-- CHÈN BÀI HÁT VÀO PLAYLIST --')
                        pos_index = int(input('Nhập vị trí index muốn chèn: ').strip())
                        if pos_index < 0:
                            print('Vị trí không hợp lệ')
                            print('Bài hát sẽ được thêm vào đầu Playlist')
                        elif pos_index > 0:
                            print('Vị trí không hợp lệ')
                            print('Bài hát sẽ được thêm vào cuối Playlist')

                        name_song = input('Nhập tên bài hát: ').strip().title()
                        name_artist = input('Nhập tên nghệ sĩ: ').strip().upper()
                        list_category = input('Nhập danh sách thể loại: ')


                        result_list_category = [category.strip() for category in list_category.split(',') if category.strip()]
                        result_song_artist = ' - '.join([name_song, name_artist])

                        print('Thông tin bài hát sau khi chuẩn hóa:')
                        print(f'Tên bài hát: {name_song}')
                        print(f'Nghệ sĩ: {name_artist}')
                        print(f'Danh sách thể loại: {result_list_category}')
                        print(f'Số lượng thể loại: {len(result_list_category)}')
                        current_playlist.insert(pos_index, result_song_artist)
                        print(f'Đã thêm bài hát vào Playlist: {result_song_artist}')


                    case "2":
                        print('-- XÓA BÀI HÁT THEO TÊN --')

                        name_song_delete = input('Nhập chính xác tên bài hát cần xóa: ')
                        if name_song_delete in current_playlist:
                            current_playlist.remove(name_song_delete)
                            print(f'Đã xóa bài hát khỏi Playlist: {name_song_delete}')
                        else:
                            print('Bài hát không tồn tại trong Playlist!!')
                    case "3":
                        print('-- XÓA BÀI HÁT CUỐI CÙNG --')
                        delete_pop = current_playlist.pop()
                        try:
                            print(f'Đã xóa bài hát cuối cùng: {delete_pop}')
                        except IndexError:
                            print('Playlist hiện đang trống, vui lòng thêm bài hát trước')


                    case "4":
                        header = '-- PLAYLIST HIỆN TẠI --'
                        print(header)
                        for index, value in enumerate(current_playlist, 1):
                            print(f'{index}. {value}')
                        print('-'*len(header))
                        print(f'Tổng số bài hát: {len(current_playlist)}')
                    case "5":
                        print('chuong trinh con da được thoát!!')
                        break
                    case _:
                        print('Lựa chọn không hợp lệ!!!')

        case "3":
            search_keyword = input('Nhập từ khóa cần tìm kiếm: ').title()
            replace_keyword = input('Nhập từ khóa thay thế: ').title()
            count = 0
            flags = False
            for index, item in enumerate(current_playlist):
                # Kiểm tra từ khóa có trong danh sách bài hát không?
                if search_keyword.lower() in str(item).lower():
                    # Nếu có:
                    old_item = item
                    # Lấy ra bài hát có từ khóa = thay từ khóa cũ thành từ khóa mới
                    new_item = str(item).replace(search_keyword, replace_keyword)
                    current_playlist[index] = new_item

                    count += 1
                    flags = True
                    print(f"{count}. {old_item}  ->  {new_item}")
            if not flags:
                print('Khong tim thay bai hat nao chua tu khoa nay')
            print(f'''
Các bài hát đã được thay đổi:
Tổng số lần thay thế thành công: {count}
            ''')

        case "4":
            print('Chuc nang 4')
        case "5":
            print('Chuog trinh da thoat!!')
            break
        case _:
            print('Lua chon khong hop le, Vui long nhap lai...')
