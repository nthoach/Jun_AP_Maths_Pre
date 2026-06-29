from pathlib import Path
import json
import re
import textwrap


ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "US_Grade7_8_Advanced_Math_60_Day_Self_Study_vi.md"
OUT = ROOT / "US_Grade7_8_Bilingual_2_Month_Daily"
AUTHOR_NAME = "Nguyễn Thế Hoạch"
AUTHOR_EMAIL = "nthoach@gmail.com"
AUTHOR_DISPLAY = f"{AUTHOR_NAME} ({AUTHOR_EMAIL})"


META = [
    (1, "Integers and the Number Line", ["Integer (số nguyên)", "Negative number (số âm)", "Absolute value (giá trị tuyệt đối)", "Opposite numbers (hai số đối nhau)", "Number line (trục số)"], "Liu Hui và các nhà toán học Trung Hoa cổ", "Trong Cửu chương toán thuật, số dương và số âm được biểu diễn bằng que tính màu khác nhau. Đây là một ý tưởng rất hiện đại: số không chỉ là lượng, mà còn có hướng. Cách nghĩ đó giúp học sinh thấy nợ, nhiệt độ âm, độ cao dưới mực biển đều là cùng một cấu trúc toán học.", "Tài khoản ngân hàng, thang máy, điểm trong trò chơi và nhiệt độ đều cần số âm. Khi học sinh hiểu trục số như một bản đồ một chiều, các phép cộng trừ số âm bớt giống mẹo và giống chuyển động hơn.", "----|----|----|----|----|----|----\n   -3   -2   -1    0    1    2    3", "Số âm không bi quan. Nó chỉ đang đi về phía bên trái của trục số.", "Một tàu ngầm ở -35 m, nổi lên 18 m rồi lặn xuống 9 m. Vị trí cuối là bao nhiêu?", "-26 m"),
    (2, "Rational Number Operations", ["Rational number (số hữu tỉ)", "Fraction (phân số)", "Reciprocal (nghịch đảo)", "Common denominator (mẫu số chung)", "Operation (phép toán)"], "Ahmes và Rhind Mathematical Papyrus", "Bản giấy cói Rhind của Ai Cập cổ cho thấy người xưa đã có kỹ thuật phân số rất tinh tế, đặc biệt là phân số đơn vị. Điều thú vị là nhiều phép tính thương mại, lương thực và đo đất đều cần phân số trước khi có ký hiệu hiện đại.", "Công thức nấu ăn, chia tiền, tốc độ, bản đồ và xác suất đều dùng phân số. Học tốt phân số giúp học sinh không bị kẹt khi vào rational expressions trong đại số.", "1/2 + 1/3 = 3/6 + 2/6 = 5/6", "Phân số không làm bài toán vỡ vụn; nó chỉ chia chiếc bánh công bằng hơn.", "Tính chính xác: -2/3 + 5/12 - 1/4.", "-1/2"),
    (3, "Fractions Decimals and Percents", ["Percent (phần trăm)", "Decimal (số thập phân)", "Equivalent forms (dạng tương đương)", "Discount (giảm giá)", "Percent change (phần trăm thay đổi)"], "Fibonacci và toán thương mại", "Trong Liber Abaci, Fibonacci giúp phổ biến hệ số Hindu-Arabic ở châu Âu, làm tính toán thương mại nhanh hơn nhiều so với số La Mã. Phần trăm trở nên hữu ích vì thương nhân cần so sánh lãi, thuế và giảm giá trên cùng thang 100.", "Đọc hóa đơn, tiền tip, sale, điểm kiểm tra và thống kê thể thao đều cần chuyển đổi fraction-decimal-percent. Đây là literacy toán học hằng ngày.", "0.25 = 25/100 = 1/4 = 25%", "Giảm 50% rồi giảm thêm 50% không phải miễn phí. Toán học rất lịch sự nhưng không dễ bị lừa.", "Một áo giá 48 USD giảm 25%, sau đó tính thuế 8% trên giá đã giảm. Giá cuối là bao nhiêu?", "38.88 USD"),
    (4, "Order of Operations and Estimation", ["Order of operations (thứ tự phép tính)", "Parentheses (ngoặc)", "Exponent (số mũ)", "Estimate (ước lượng)", "Reasonableness (tính hợp lý)"], "Robert Recorde và ký hiệu bằng", "Dấu bằng = được Robert Recorde giới thiệu năm 1557 vì ông cho rằng không gì có thể bằng nhau hơn hai đường thẳng song song. Ký hiệu toán học giúp giảm hiểu lầm, còn thứ tự phép tính giúp mọi người đọc cùng một biểu thức theo cùng một cách.", "Máy tính, bảng tính và lập trình đều cần thứ tự phép tính. Ước lượng là dây an toàn: nếu kết quả quá lớn hoặc quá nhỏ, ta biết cần kiểm tra.", "3 + 2 x 5^2 = 3 + 2 x 25 = 53", "Ngoặc là cách toán học nói: hãy xử lý chuyện gia đình trước.", "Không dùng máy tính, ước lượng 19.8 x 51.2 rồi tính chính xác nếu cần.", "Ước lượng khoảng 1000; chính xác 1013.76"),
    (5, "Exponents and Powers", ["Power (lũy thừa)", "Base (cơ số)", "Exponent (số mũ)", "Zero exponent (số mũ không)", "Negative exponent (số mũ âm)"], "René Descartes", "Descartes không chỉ nổi tiếng với tọa độ; ông cũng góp phần phổ biến ký hiệu số mũ hiện đại. Khi viết x^2 thay vì mô tả bằng lời, toán học trở nên nén hơn và dễ thao tác hơn.", "Lũy thừa mô tả diện tích, thể tích, tăng trưởng dân số, bộ nhớ máy tính và khoảng cách thiên văn. Nó là ngôn ngữ của scale.", "2^1=2, 2^2=4, 2^3=8, 2^4=16", "Số mũ là cách toán học nói: tôi đã nhân lặp lại nhưng muốn viết ít hơn.", "Rút gọn: (3^4 x 3^-2) / 3.", "3"),
    (6, "Scientific Notation", ["Scientific notation (ký hiệu khoa học)", "Power of ten (lũy thừa của 10)", "Magnitude (bậc lớn)", "Scale (thang đo)", "Significant digit (chữ số có nghĩa)"], "Archimedes và Sand Reckoner", "Archimedes từng viết Sand Reckoner để ước lượng số hạt cát có thể lấp đầy vũ trụ theo quan niệm thời đó. Ông cần một hệ thống gọi tên số rất lớn. Ký hiệu khoa học ngày nay làm việc đó cực gọn.", "Từ kích thước virus đến khoảng cách giữa các sao, khoa học cần so sánh các số chênh nhau hàng triệu hoặc hàng tỷ lần.", "6.02 x 10^23 is huge\n3.0 x 10^-6 is tiny", "Nếu số quá dài, ký hiệu khoa học cho nó một chiếc vali kéo.", "Tính: (4 x 10^7)(2.5 x 10^-3). Viết ở ký hiệu khoa học.", "1.0 x 10^5"),
    (7, "Square Roots and Irrational Numbers", ["Square root (căn bậc hai)", "Irrational number (số vô tỉ)", "Perfect square (số chính phương)", "Approximation (xấp xỉ)", "Radical (dấu căn)"], "Hippasus và khủng hoảng số vô tỉ", "Truyền thuyết kể rằng phát hiện sqrt(2) không phải phân số đã gây chấn động trong trường phái Pythagoras. Dù chi tiết lịch sử còn tranh luận, ý tưởng thì rất thật: có những độ dài không thể viết bằng tỉ số số nguyên.", "Đường chéo màn hình, khoảng cách tọa độ và công thức vật lý đều cần căn bậc hai. Số vô tỉ dạy học sinh rằng thế giới số rộng hơn phân số.", "square side 1 -> diagonal sqrt(2)", "Số vô tỉ không vô lý. Nó chỉ từ chối viết dưới dạng phân số.", "Không dùng máy tính, chứng minh sqrt(20) nằm giữa 4 và 5, rồi rút gọn sqrt(20).", "Vì 16<20<25; sqrt(20)=2sqrt(5)"),
    (8, "Coordinate Plane", ["Coordinate plane (mặt phẳng tọa độ)", "Ordered pair (cặp có thứ tự)", "Quadrant (góc phần tư)", "x-axis (trục x)", "y-axis (trục y)"], "René Descartes và hình học giải tích", "Câu chuyện nổi tiếng kể rằng Descartes nhìn con ruồi trên trần nhà và nghĩ đến việc xác định vị trí bằng hai khoảng cách. Dù câu chuyện có thể được tô điểm, hệ tọa độ thật sự đã nối hình học với đại số.", "Bản đồ, GPS, thiết kế game và robot đều cần tọa độ. Một điểm không chỉ là dấu chấm; nó là dữ liệu có cấu trúc.", "      y\n      |\n--+---+--- x\n      |", "Tọa độ là địa chỉ nhà của một điểm. Nếu viết ngược x và y, thư sẽ lạc.", "Điểm A(-3,4), B(5,4). Khoảng cách AB là bao nhiêu và vì sao?", "8, vì chỉ thay đổi hoành độ"),
    (9, "Ratios and Unit Rates", ["Ratio (tỉ số)", "Unit rate (tốc độ đơn vị)", "Equivalent ratio (tỉ số tương đương)", "Rate (tốc độ/tỉ lệ)", "Per (mỗi)"], "Eudoxus và lý thuyết tỉ lệ", "Người Hy Lạp cổ, đặc biệt là Eudoxus, phát triển lý thuyết tỉ lệ để xử lý cả độ dài hữu tỉ và vô tỉ. Tỉ lệ là cây cầu giữa số học và hình học.", "Giá mỗi ounce, tốc độ mỗi giờ, điểm mỗi trận, nhịp tim mỗi phút: unit rate giúp so sánh công bằng.", "240 km / 3 h = 80 km/h", "Từ 'per' nhỏ bé nhưng quyền lực: nó bắt mọi thứ phải công bằng trên một đơn vị.", "Một vận động viên chạy 7.5 km trong 30 phút. Tốc độ km/h là bao nhiêu?", "15 km/h"),
    (10, "Proportional Relationships", ["Proportional relationship (quan hệ tỉ lệ thuận)", "Constant of proportionality (hằng số tỉ lệ)", "Origin (gốc tọa độ)", "Linear model (mô hình tuyến tính)", "Multiplier (hệ số nhân)"], "Galileo và định lượng chuyển động", "Galileo làm khoa học bằng cách đo và tìm quan hệ giữa đại lượng. Khi ta nói y = kx, ta đang dùng tinh thần đó: thay vì chỉ nói 'nhiều hơn', ta nói chính xác nhiều hơn bao nhiêu.", "Công thức giá vé, số tiền theo giờ làm, quãng đường theo thời gian khi tốc độ không đổi đều là proportional relationships.", "y = kx goes through (0,0)", "Nếu đồ thị tỉ lệ thuận không đi qua gốc, nó đang giấu một khoản phí ban đầu.", "Một công thức có các điểm (2,9), (4,18), (6,27). Có tỉ lệ thuận không? k là gì?", "Có; k=4.5"),
    (11, "Percent Change and Percent Error", ["Percent change (phần trăm thay đổi)", "Percent error (sai số phần trăm)", "Original value (giá trị ban đầu)", "New value (giá trị mới)", "Relative change (thay đổi tương đối)"], "Các nhà thiên văn và sai số đo", "Thiên văn học cổ đại phải làm việc với phép đo không hoàn hảo. Biết sai số quan trọng chẳng kém biết kết quả, vì nó cho thấy mô hình đáng tin đến mức nào.", "Giảm giá, lạm phát, tăng trưởng kênh YouTube, tốc độ tiến bộ trong thể thao: phần trăm thay đổi giúp so sánh khi giá trị ban đầu khác nhau.", "change/original x 100%", "Sai số không phải kẻ thù. Nó là tin nhắn: 'kiểm tra lại mô hình nhé'.", "Một giá trị ước lượng là 92, giá trị thật là 80. Sai số phần trăm là bao nhiêu?", "15%"),
    (12, "Scale Drawings and Maps", ["Scale drawing (bản vẽ tỉ lệ)", "Scale factor (hệ số tỉ lệ)", "Map scale (tỉ lệ bản đồ)", "Actual distance (khoảng cách thật)", "Model (mô hình)"], "Eratosthenes đo Trái Đất", "Eratosthenes dùng bóng mặt trời ở hai thành phố và lập luận tỉ lệ để ước lượng chu vi Trái Đất. Câu chuyện này rất đẹp vì chỉ dùng hình học, ánh nắng và suy luận.", "Bản đồ, mô hình kiến trúc, bản thiết kế LEGO và game maps đều dùng scale. Biết scale giúp đi từ hình nhỏ đến thế giới thật.", "1 cm on map = 5 km real", "Bản đồ không làm thế giới nhỏ lại; nó chỉ làm thế giới vừa trang giấy.", "Bản đồ tỉ lệ 1 inch : 12 miles. Hai điểm cách 3.5 inches trên bản đồ. Khoảng cách thật?", "42 miles"),
    (13, "Algebraic Expressions", ["Variable (biến)", "Expression (biểu thức)", "Term (hạng tử)", "Coefficient (hệ số)", "Like terms (hạng tử đồng dạng)"], "Al-Khwarizmi", "Tên algebra đến từ al-jabr trong tác phẩm của Al-Khwarizmi. Ông không dùng ký hiệu như hôm nay, nhưng ý tưởng biến bài toán thành cấu trúc có thể giải là nền móng của đại số.", "Biểu thức cho phép mô tả tiền, điểm, khoảng cách và quy tắc game mà không cần biết trước mọi số.", "3x + 2x = 5x", "Biến không bí ẩn. Nó chỉ là một chiếc hộp chờ số bước vào.", "Rút gọn: 5a - 3 + 2a + 11 - a.", "6a + 8"),
    (14, "Distributive Property and Factoring", ["Distributive property (tính phân phối)", "Factor (nhân tử)", "Expand (khai triển)", "Factor out (đặt nhân tử chung)", "Area model (mô hình diện tích)"], "Euclid và đại số hình học", "Trong Elements, nhiều đẳng thức đại số được hiểu bằng hình học diện tích. Khi viết a(b+c)=ab+ac, ta đang chia một hình chữ nhật lớn thành hai hình nhỏ.", "Tính nhẩm, mở ngoặc, đặt nhân tử chung và chuẩn bị factoring bậc hai đều dựa vào distributive property.", "a(b+c) = ab + ac", "Phân phối giống chia pizza: mỗi người trong ngoặc đều được nhân.", "Factor hoàn toàn: 18x + 24.", "6(3x+4)"),
    (15, "One and Two Step Equations", ["Equation (phương trình)", "Solution (nghiệm)", "Inverse operation (phép toán ngược)", "Balance (cân bằng)", "Isolate the variable (cô lập biến)"], "Al-Khwarizmi và thuật giải", "Al-Khwarizmi trình bày các bước có hệ thống để giải phương trình. Từ algorithm cũng gắn với tên ông. Giải phương trình là làm theo một thuật toán hợp lý, không phải đoán mò.", "Từ tìm số tháng tiết kiệm đến tính tuổi, phương trình biến câu chuyện thành phép giải.", "3x - 5 = 16 -> x = 7", "Phương trình giống cân thăng bằng. Nếu con chỉ lấy kẹo một bên, cân sẽ giận.", "Giải: 4(x - 3) = 28.", "x=10"),
    (16, "Multi Step Equations", ["Multi-step equation (phương trình nhiều bước)", "Combine like terms (gộp hạng tử đồng dạng)", "Check (kiểm tra nghiệm)", "Identity (đẳng thức đúng mọi x)", "No solution (vô nghiệm)"], "Diophantus", "Diophantus nghiên cứu các phương trình với số nguyên và được xem như một nhân vật quan trọng trong lịch sử đại số. Ông cho thấy phương trình có thể là câu đố sâu sắc, không chỉ bài tính.", "Các gói thuê bao, bài toán tuổi và mô hình chi phí thường có nhiều bước và biến ở hai vế.", "2(x+4)=3x-5 -> x=13", "Nếu hai vế biến mất hết và còn 5=5, phương trình đang nói: ai cũng đúng.", "Giải và phân loại: 3(x+2)=3x+6.", "Vô số nghiệm"),
    (17, "Inequalities", ["Inequality (bất đẳng thức)", "Solution set (tập nghiệm)", "Boundary (biên)", "Constraint (ràng buộc)", "Reverse the sign (đổi chiều dấu)"], "Thomas Harriot và ký hiệu bất đẳng thức", "Các ký hiệu < và > được Thomas Harriot dùng trong thế kỷ 17. Một ký hiệu nhỏ đã giúp diễn đạt ý tưởng 'nhỏ hơn' và 'lớn hơn' rất nhanh.", "Ngân sách tối đa, chiều cao tối thiểu khi đi tàu lượn, tốc độ an toàn và điểm cần đạt đều là inequalities.", "x > -4: open circle, arrow right", "Khi nhân chia với số âm, dấu bất đẳng thức quay xe. Toán cũng biết đổi chiều.", "Giải: -3x + 7 >= 16.", "x <= -3"),
    (18, "Systems of Equations", ["System of equations (hệ phương trình)", "Substitution (phương pháp thế)", "Elimination (phương pháp khử)", "Intersection (giao điểm)", "Simultaneous conditions (điều kiện đồng thời)"], "Cửu chương toán thuật và bảng que tính", "Người Trung Hoa cổ đã giải hệ phương trình bằng cách sắp xếp hệ số trong bảng, rất gần với ma trận. Điều này cho thấy đại số tuyến tính có rễ lịch sử rất sâu.", "Khi hai gói cước, hai đường chuyển động hoặc hai điều kiện cùng đúng, ta cần hệ phương trình.", "x+y=10\nx-y=2\n=> x=6, y=4", "Một phương trình là một lời hứa. Hệ phương trình là nhiều lời hứa cùng lúc.", "Giải hệ: x + y = 14, x - y = 4.", "x=9, y=5"),
    (19, "Word Problems and Modeling", ["Mathematical model (mô hình toán học)", "Variable definition (định nghĩa biến)", "Assumption (giả định)", "Interpretation (diễn giải)", "Context (ngữ cảnh)"], "Maryam Mirzakhani và sức mạnh của mô hình", "Maryam Mirzakhani nghiên cứu các bề mặt và hình học rất sâu, nhưng điểm truyền cảm hứng là cách bà vẽ, tưởng tượng và biến hình ảnh thành lập luận. Mô hình hóa bắt đầu từ việc dám biểu diễn một tình huống phức tạp.", "Toán ứng dụng không bắt đầu bằng công thức; nó bắt đầu bằng câu hỏi rõ ràng và biến được định nghĩa tốt.", "Story -> variable -> equation -> answer -> meaning", "Nếu không đặt biến, bài toán chữ sẽ đặt bẫy ngược lại.", "Một lớp thuê xe bus 180 USD cộng 12 USD mỗi học sinh. Tổng 492 USD. Có bao nhiêu học sinh?", "26 học sinh"),
    (20, "Dimensional Analysis", ["Unit (đơn vị)", "Dimensional analysis (phân tích đơn vị)", "Conversion factor (hệ số đổi đơn vị)", "Cancel units (triệt tiêu đơn vị)", "Rate unit (đơn vị tốc độ)"], "Mars Climate Orbiter", "Năm 1999, Mars Climate Orbiter thất bại một phần do nhầm đơn vị giữa pound-force seconds và newton seconds. Đây là bài học đắt giá: đơn vị không phải phần trang trí sau con số.", "Nấu ăn, y tế, kỹ thuật, du lịch và vật lý đều cần đổi đơn vị. Đơn vị là cách kiểm tra logic.", "60 mi/h x 2 h = 120 mi", "Đơn vị là thám tử. Nó nhìn đáp án và hỏi: 'Anh từ đâu đến?'", "Đổi 72 inches sang feet, rồi sang yards.", "6 feet = 2 yards"),
    (21, "Slope as Rate of Change", ["Slope (độ dốc)", "Rate of change (tốc độ thay đổi)", "Rise (độ tăng dọc)", "Run (độ tăng ngang)", "Average rate (tốc độ trung bình)"], "Nicole Oresme", "Oresme thời Trung cổ đã dùng hình để biểu diễn đại lượng thay đổi, một bước rất sớm hướng tới đồ thị. Khi học slope, ta đang học cách nhìn sự thay đổi bằng hình.", "Tốc độ xe, tiền theo giờ, nhiệt độ theo thời gian và số người xem video đều có rate of change.", "m = change in y / change in x", "Slope dương là leo dốc. Slope âm là xuống dốc. Slope bằng 0 là sofa.", "Tìm slope qua (-2, 7) và (4, -5).", "-2"),
    (22, "Linear Equations", ["Linear equation (phương trình tuyến tính)", "Slope-intercept form (dạng hệ số góc-tung độ gốc)", "y-intercept (tung độ gốc)", "Initial value (giá trị ban đầu)", "Graph (đồ thị)"], "Descartes và đường thẳng đại số", "Sau Descartes, một đường thẳng có thể được viết bằng phương trình. Đây là cuộc hôn phối giữa hình học và đại số: hình vẽ nói bằng ký hiệu, ký hiệu vẽ thành hình.", "Mọi mô hình có phí ban đầu và tốc độ cố định đều là linear equation.", "y = mx + b", "b là điểm bắt đầu. m là tính cách: tăng nhanh hay chậm.", "Đường có slope -3 đi qua (2,5). Viết dạng y=mx+b.", "y=-3x+11"),
    (23, "Interpreting Linear Graphs", ["Graph interpretation (diễn giải đồ thị)", "Intercept (giao trục)", "Trend (xu hướng)", "Input (đầu vào)", "Output (đầu ra)"], "William Playfair", "William Playfair phổ biến line chart và bar chart vào thế kỷ 18. Ông hiểu rằng một hình vẽ tốt có thể làm dữ liệu trở nên dễ đọc hơn bảng số dài.", "Đọc hóa đơn điện, biểu đồ tiết kiệm, quãng đường theo thời gian và báo cáo dữ liệu đều cần graph interpretation.", "initial value = intercept\nrate = slope", "Đồ thị không im lặng. Nó chỉ nói bằng hình.", "Trong C=25+8h, giải thích 25 và 8 theo ngữ cảnh thuê xe đạp.", "25 là phí ban đầu; 8 là USD mỗi giờ"),
    (24, "Parallel and Perpendicular Lines", ["Parallel lines (đường song song)", "Perpendicular lines (đường vuông góc)", "Negative reciprocal (nghịch đảo đối dấu)", "Slope relationship (quan hệ độ dốc)", "Right angle (góc vuông)"], "Euclid", "Euclid xây dựng hình học bằng định nghĩa và tiên đề. Đường song song và góc vuông là những viên gạch cơ bản trong hệ thống đó.", "Thiết kế nhà, bản đồ đường phố, màn hình, sân thể thao và đồ họa đều dùng song song/vuông góc.", "parallel: same slope\nperpendicular: m1*m2=-1", "Hai đường song song giống bạn thân: đi cùng hướng nhưng không đụng nhau.", "Tìm slope của đường vuông góc với y = (2/5)x - 1.", "-5/2"),
    (25, "Functions as Machines", ["Function (hàm số)", "Input (đầu vào)", "Output (đầu ra)", "Function notation (ký hiệu hàm)", "Rule (quy tắc)"], "Leonhard Euler", "Euler giúp phổ biến ký hiệu f(x), một trong những ký hiệu mạnh nhất của toán học. Ký hiệu này cho phép nói về cả một quy tắc thay vì từng phép tính riêng lẻ.", "App, game, máy bán hàng và công thức tính tiền đều hoạt động như functions: nhập một thứ, nhận một kết quả.", "x -> [ f ] -> f(x)", "Hàm số giống máy xay sinh tố. Nhưng đừng cho cùng một quả chuối ra hai ly khác nhau.", "Nếu f(x)=3x^2-2, tính f(-4).", "46"),
    (26, "Tables Graphs and Rules", ["Table (bảng)", "Graph (đồ thị)", "Rule (quy tắc)", "Representation (biểu diễn)", "Pattern (mẫu hình)"], "Florence Nightingale", "Nightingale dùng biểu đồ để thuyết phục cải cách bệnh viện. Bà cho thấy biểu diễn dữ liệu đúng có thể thay đổi quyết định của con người.", "Một dữ liệu có thể được nhìn bằng bảng, đồ thị hoặc công thức. Chuyển đổi giữa chúng là kỹ năng trung tâm của đại số.", "table -> points -> graph -> rule", "Bảng là nhật ký, đồ thị là ảnh, công thức là tính cách.", "Lập bảng cho y=2x-3 với x=-1,0,1,2.", "-5,-3,-1,1"),
    (27, "Comparing Functions", ["Compare functions (so sánh hàm)", "Initial value (giá trị ban đầu)", "Growth rate (tốc độ tăng)", "Intersection (giao điểm)", "Model choice (chọn mô hình)"], "Ada Lovelace", "Ada Lovelace nhìn thấy máy tính không chỉ tính số mà còn thao tác ký hiệu. So sánh quy tắc là bước đầu của tư duy thuật toán: quy tắc nào hiệu quả hơn và khi nào?", "So sánh gói cước, kế hoạch tiết kiệm, tốc độ tải dữ liệu hoặc chiến lược game đều là comparing functions.", "A starts high, B grows faster -> intersection matters", "Hàm nào thắng? Câu trả lời toán học hay nhất thường là: còn tùy x.", "A(x)=4x+10, B(x)=7x+1. Khi nào B vượt A?", "Sau x>3; bằng nhau tại x=3"),
    (28, "Domain and Piecewise Functions", ["Domain (miền xác định)", "Piecewise function (hàm từng đoạn)", "Restriction (điều kiện hạn chế)", "Rule by interval (quy tắc theo khoảng)", "Valid input (đầu vào hợp lệ)"], "Peter Dirichlet", "Dirichlet giúp mở rộng cách hiểu về function như một quy tắc gán giá trị, không nhất thiết phải là công thức trơn tru. Điều này mở cửa cho piecewise functions.", "Thuế, phí ship, vé theo độ tuổi và bảng giá điện đều dùng hàm từng đoạn.", "if x<50: fee=5\nif x>=50: fee=0", "Hàm từng đoạn giống nhà hàng: menu trưa và menu tối khác nhau.", "Viết domain của y = 1/(x-4).", "x != 4"),
    (29, "Translations and Reflections", ["Translation (tịnh tiến)", "Reflection (phản xạ)", "Symmetry (đối xứng)", "Image (ảnh sau biến hình)", "Preimage (hình ban đầu)"], "Nghệ nhân hình học Alhambra", "Các hoa văn Hồi giáo ở Alhambra dùng tịnh tiến, phản xạ và quay để tạo đối xứng phong phú. Đây là bằng chứng rằng toán học không chỉ ở sách giáo khoa mà còn ở nghệ thuật.", "Logo, gạch lát, thiết kế game và chỉnh ảnh đều dùng transformations.", "(x,y)->(x+3,y-2)\nreflect y-axis: (x,y)->(-x,y)", "Phản xạ qua gương toán học không làm tóc đẹp hơn, nhưng làm tọa độ đổi dấu.", "Phản xạ điểm (-6, 2) qua trục y rồi tịnh tiến bởi <3,-5>.", "(9,-3)"),
    (30, "Rotations and Dilations", ["Rotation (phép quay)", "Dilation (phép vị tự/phóng)", "Scale factor (hệ số tỉ lệ)", "Center of dilation (tâm vị tự)", "Rigid motion (phép dời hình)"], "Katherine Johnson và hình học quỹ đạo", "Katherine Johnson dùng hình học giải tích và tính toán chính xác để hỗ trợ các chuyến bay không gian của NASA. Tọa độ, quay và quỹ đạo không chỉ là hình vẽ; chúng đưa con người vào không gian.", "Đồ họa máy tính, hoạt hình, robot và bản đồ dùng rotations/dilations liên tục.", "90 deg CCW: (x,y)->(-y,x)\nscale k: (x,y)->(kx,ky)", "Phóng to bài kiểm tra không làm điểm cao hơn, nhưng phóng hình thì hợp lệ.", "Quay (7,-2) 90 độ ngược chiều kim đồng hồ quanh gốc.", "(2,7)"),
    (31, "Angles and Parallel Lines", ["Angle (góc)", "Vertical angles (góc đối đỉnh)", "Supplementary angles (góc bù)", "Corresponding angles (góc đồng vị)", "Alternate interior angles (góc so le trong)"], "Euclid và Elements", "Elements của Euclid là mẫu mực của suy luận hình học. Từ các quan hệ góc đơn giản, người học bước vào thế giới chứng minh.", "Cầu, mái nhà, bản vẽ kỹ thuật và bản đồ đường phố đều dùng quan hệ góc.", "parallel lines + transversal -> equal angle pairs", "Góc đối đỉnh giống sinh đôi: nhìn ngược hướng nhưng bằng nhau.", "Hai đường song song bị cắt bởi một đường. Một góc là 118 độ. Góc so le trong tương ứng là bao nhiêu?", "118 độ"),
    (32, "Triangle Congruence", ["Triangle congruence (tam giác tương đẳng)", "SSS (cạnh-cạnh-cạnh)", "SAS (cạnh-góc-cạnh)", "ASA (góc-cạnh-góc)", "Corresponding parts (phần tương ứng)"], "Euclid và chứng minh tam giác", "Nhiều mệnh đề trong Euclid dựa vào việc chứng minh hai tam giác bằng nhau. Khi hai tam giác congruent, ta biết rất nhiều điều mà không cần đo lại.", "Khảo sát đất, kỹ thuật cầu và thiết kế cơ khí dùng tam giác vì tam giác cứng và xác định tốt.", "SSS: 3 matching sides -> congruent", "Tam giác là hình rất nghiêm túc: ba cạnh quyết định nó là ai.", "Hai tam giác có AB=DE, BC=EF, AC=DF. Kết luận gì?", "Tam giác ABC tương đẳng tam giác DEF theo SSS"),
    (33, "Similarity", ["Similarity (đồng dạng)", "Scale factor (hệ số tỉ lệ)", "Corresponding angles (góc tương ứng)", "Corresponding sides (cạnh tương ứng)", "Proportion (tỉ lệ thức)"], "Thales", "Câu chuyện Thales đo chiều cao kim tự tháp bằng bóng minh họa sức mạnh của similar triangles. Ta không cần trèo lên kim tự tháp nếu biết dùng tỉ lệ.", "Ảnh phóng to, bản đồ, mô hình 3D và đo chiều cao cây bằng bóng đều dùng similarity.", "same shape, different size", "Đồng dạng là khi hình em bé và hình người lớn có cùng dáng.", "Hai tam giác đồng dạng có cạnh tương ứng 6 -> 15. Cạnh 10 ứng với bao nhiêu?", "25"),
    (34, "Pythagorean Theorem", ["Pythagorean theorem (định lý Pythagoras)", "Right triangle (tam giác vuông)", "Hypotenuse (cạnh huyền)", "Leg (cạnh góc vuông)", "Pythagorean triple (bộ ba Pythagoras)"], "Babylon và Pythagoras", "Các bảng Babylon cho thấy người xưa biết các bộ ba như 3-4-5 từ rất sớm. Tên Pythagoras gắn với định lý, nhưng ý tưởng xuất hiện ở nhiều nền văn minh.", "Đo đường chéo màn hình, khoảng cách ngắn nhất, xây góc vuông và thiết kế ramp đều dùng định lý này.", "a^2 + b^2 = c^2", "Cạnh huyền không huyền bí. Nó chỉ đối diện góc vuông.", "Một tam giác vuông có cạnh huyền 25 và một cạnh 7. Cạnh kia?", "24"),
    (35, "Distance Formula", ["Distance formula (công thức khoảng cách)", "Coordinate geometry (hình học tọa độ)", "Delta x (độ thay đổi x)", "Delta y (độ thay đổi y)", "Midpoint (trung điểm)"], "Descartes và Fermat", "Descartes và Fermat phát triển hình học tọa độ, cho phép dùng đại số để giải hình học. Công thức khoảng cách là Pythagoras mặc áo tọa độ.", "GPS, game maps, computer vision và robot navigation đều phải tính khoảng cách giữa các điểm.", "d=sqrt((dx)^2+(dy)^2)", "Khoảng cách tọa độ là Pythagoras đi du lịch trên bản đồ.", "Tính khoảng cách giữa (-4,1) và (2,9).", "10"),
    (36, "Circles and Pi", ["Circle (đường tròn)", "Radius (bán kính)", "Diameter (đường kính)", "Circumference (chu vi)", "Pi (số pi)"], "Archimedes", "Archimedes dùng đa giác nội tiếp và ngoại tiếp để kẹp giá trị pi. Đây là một câu chuyện tuyệt vời về xấp xỉ: thay vì biết chính xác ngay, ta bao vây đáp án.", "Bánh xe, pizza, đồng hồ, ống nước, quỹ đạo và sóng tròn đều cần circle math.", "C = 2*pi*r\nA = pi*r^2", "Pi là số nổi tiếng đến mức có ngày sinh nhật riêng: 3/14.", "Một bánh xe bán kính 0.35 m quay 100 vòng. Xe đi khoảng bao xa theo pi?", "70pi m, khoảng 219.9 m"),
    (37, "Surface Area and Volume", ["Surface area (diện tích bề mặt)", "Volume (thể tích)", "Prism (lăng trụ)", "Cylinder (hình trụ)", "Net (hình khai triển)"], "Bonaventura Cavalieri", "Cavalieri phát triển ý tưởng so sánh thể tích bằng các lát cắt, một tiền thân của tích phân. Khi tính volume = base area x height, ta đang xếp các lát giống nhau.", "Đóng gói, bể nước, hộp quà, lon nước và in 3D đều cần surface area/volume.", "Volume = area of base x height", "Thể tích hỏi: chứa được bao nhiêu? Diện tích bề mặt hỏi: bọc giấy mệt cỡ nào?", "Hình trụ bán kính 4, cao 9. Thể tích?", "144pi"),
    (38, "Composite Figures", ["Composite figure (hình ghép)", "Decompose (chia nhỏ)", "Area (diện tích)", "Subtract strategy (chiến lược lấy phần lớn trừ phần thiếu)", "Approximation (xấp xỉ)"], "Bernhard Riemann và chia nhỏ diện tích", "Riemann nổi tiếng với ý tưởng cộng diện tích của nhiều hình chữ nhật nhỏ để xấp xỉ diện tích dưới đường cong. Hình ghép ở lớp 7-8 là phiên bản hữu hạn của tư duy đó.", "Thiết kế phòng, lát gạch, sơn tường và bản đồ đất đều có hình không chuẩn cần chia nhỏ.", "big rectangle - missing corner", "Hình ghép giống bài toán LEGO: tháo ra đúng mảnh thì dễ.", "Hình chữ nhật 12 x 9 bị cắt một tam giác vuông có hai cạnh góc vuông 3 và 4. Diện tích còn lại?", "102"),
    (39, "Scatter Plots and Association", ["Scatter plot (biểu đồ phân tán)", "Association (mối liên hệ)", "Outlier (giá trị ngoại lai)", "Correlation (tương quan)", "Causation (nhân quả)"], "Galton và Pearson", "Galton và Pearson phát triển correlation để đo mức độ hai biến đi cùng nhau. Nhưng lịch sử thống kê cũng dạy bài học cẩn thận: correlation không tự động là causation.", "Dữ liệu thể thao, y tế, mạng xã hội và khoa học khí hậu đều dùng scatter plots.", ".   .\n  .   .\n    .   .  positive trend", "Tương quan không phải lời cầu hôn nhân quả.", "Nêu một cặp biến có tương quan dương nhưng có thể bị biến thứ ba gây nhiễu.", "Kem bán ra và số ca đuối nước; thời tiết nóng là biến nhiễu"),
    (40, "Line of Best Fit", ["Line of best fit (đường xu hướng phù hợp nhất)", "Interpolation (nội suy)", "Extrapolation (ngoại suy)", "Residual (phần dư)", "Least squares (bình phương tối thiểu)"], "Gauss và Legendre", "Least squares được Legendre công bố và Gauss cũng dùng trong thiên văn. Mục tiêu là tìm đường làm sai số tổng thể nhỏ nhất, đặc biệt khi đo đạc có nhiễu.", "Dự báo doanh số, chiều cao cây, điểm số và dữ liệu thời tiết dùng trend lines nhưng phải biết giới hạn.", "data -> trend line -> cautious prediction", "Ngoại suy quá xa giống dự báo thời tiết cho sinh nhật năm sau.", "Dữ liệu từ x=0 đến x=10. Dự báo tại x=8 và x=30 khác nhau thế nào?", "x=8 là nội suy đáng tin hơn; x=30 là ngoại suy rủi ro"),
    (41, "Center and Spread", ["Mean (trung bình)", "Median (trung vị)", "Range (khoảng biến thiên)", "IQR (khoảng tứ phân vị)", "MAD (độ lệch tuyệt đối trung bình)"], "Florence Nightingale", "Nightingale không chỉ là y tá; bà là người dùng dữ liệu xuất sắc. Biểu đồ của bà giúp thuyết phục chính quyền cải thiện điều kiện bệnh viện.", "Chọn đại diện cho dữ liệu lương, điểm kiểm tra, thời gian chạy hoặc giá nhà cần biết center và spread.", "mean: balance point\nmedian: middle value", "Mean rất nhạy cảm. Một outlier bước vào là cả lớp trung bình đổi mood.", "Dữ liệu 3,4,5,6,100. Mean và median là gì? Cái nào mô tả điển hình hơn?", "Mean=23.6, median=5; median mô tả điển hình hơn"),
    (42, "Sampling and Bias", ["Population (tổng thể)", "Sample (mẫu)", "Random sample (mẫu ngẫu nhiên)", "Bias (thiên lệch)", "Inference (suy luận thống kê)"], "W. Edwards Deming", "Deming dùng thống kê để cải tiến chất lượng sản xuất. Một bài học lớn: dữ liệu tốt bắt đầu từ cách lấy mẫu tốt, không chỉ từ công thức đẹp.", "Khảo sát trường học, bình chọn online, nghiên cứu y tế và kiểm tra chất lượng đều phụ thuộc sampling.", "bad sample -> bad conclusion", "Mẫu thiên lệch giống hỏi fan đội A xem đội nào hay nhất.", "Muốn biết món ăn trưa yêu thích của toàn trường, vì sao chỉ hỏi hàng đầu tiên trong cafeteria có thể bias?", "Vì nhóm đó không đại diện toàn trường; thời điểm và vị trí chọn mẫu gây thiên lệch"),
    (43, "Simple Probability", ["Probability (xác suất)", "Event (biến cố)", "Outcome (kết quả)", "Sample space (không gian mẫu)", "Complement (biến cố bổ sung)"], "Pascal và Fermat", "Pascal và Fermat trao đổi thư về bài toán chia tiền trong trò chơi chưa kết thúc. Những câu hỏi cờ bạc đó góp phần khai sinh xác suất hiện đại.", "Trò chơi, thời tiết, bảo hiểm, y học và quyết định hằng ngày đều cần probability.", "P(event)=favorable/total", "Xác suất không đoán tương lai chắc chắn; nó đo sự thiếu chắc chắn một cách có kỷ luật.", "Tung hai đồng xu. Xác suất có ít nhất một mặt H?", "3/4"),
    (44, "Counting Principles", ["Counting principle (quy tắc đếm)", "Tree diagram (sơ đồ cây)", "Combination (tổ hợp)", "Permutation (hoán vị)", "Outcome count (số kết quả)"], "Blaise Pascal", "Tam giác Pascal cho thấy các mẫu đếm xuất hiện trong khai triển nhị thức và xác suất. Một bảng số đơn giản có thể chứa rất nhiều cấu trúc.", "Mật khẩu, lịch thi đấu, thực đơn, trang phục và xác suất đều bắt đầu từ đếm đúng.", "choices multiply across independent steps", "Đếm sai trong xác suất giống mời thiếu khách trong tiệc sinh nhật.", "Có 4 áo, 3 quần, 2 đôi giày. Có bao nhiêu bộ?", "24"),
    (45, "Probability Simulation", ["Simulation (mô phỏng)", "Trial (lần thử)", "Experimental probability (xác suất thực nghiệm)", "Theoretical probability (xác suất lý thuyết)", "Randomness (ngẫu nhiên)"], "Stanislaw Ulam và John von Neumann", "Monte Carlo methods phát triển mạnh khi các nhà khoa học dùng số ngẫu nhiên để xấp xỉ bài toán khó trong vật lý. Tên gọi lấy cảm hứng từ sòng bạc Monte Carlo.", "Mô phỏng giúp kiểm tra chiến lược game, rủi ro tài chính, lan truyền bệnh và nhiều hệ thống khó tính công thức.", "repeat experiment many times -> estimate probability", "Máy tính tung xúc xắc không mỏi tay, nhưng vẫn cần con người hỏi câu đúng.", "Một mô phỏng có 57 lần thành công trong 150 trials. Xác suất thực nghiệm?", "0.38"),
    (46, "Conditional Probability", ["Conditional probability (xác suất có điều kiện)", "Given (biết rằng/điều kiện)", "Base rate (tỉ lệ nền)", "False positive (dương tính giả)", "Update (cập nhật)"], "Thomas Bayes", "Bayes đưa ra cách cập nhật xác suất khi có bằng chứng mới. Ý tưởng này hiện nằm sau lọc spam, chẩn đoán y khoa và machine learning.", "Khi biết thêm thông tin, mẫu số thay đổi. Đó là chìa khóa của conditional probability.", "P(A|B) = among B, fraction also A", "Điều kiện mới giống kính lọc: ta chỉ nhìn phần dữ liệu còn lại.", "Trong 30 học sinh, 12 chơi thể thao, 5 chơi thể thao và nhạc. Biết một bạn chơi thể thao, xác suất bạn đó chơi nhạc?", "5/12"),
    (47, "Quadratic Patterns", ["Quadratic function (hàm bậc hai)", "Parabola (parabol)", "Second difference (sai khác bậc hai)", "Vertex (đỉnh)", "Nonlinear (phi tuyến)"], "Galileo và chuyển động rơi", "Galileo phát hiện chuyển động rơi có quan hệ bậc hai với thời gian trong mô hình lý tưởng. Đây là một bước quan trọng dẫn đến vật lý toán học.", "Bóng bay, vòi phun nước, cầu vòm và lợi nhuận theo giá đôi khi có mô hình parabol.", "1,4,9,16 -> second differences constant", "Parabol là nụ cười của hàm bậc hai, trừ khi nó quay xuống.", "Dãy 2, 6, 12, 20, 30 có second differences là gì?", "2,2,2"),
    (48, "Factoring Quadratics", ["Quadratic expression (biểu thức bậc hai)", "Factoring (phân tích nhân tử)", "Zero product property (tính chất tích bằng không)", "Area model (mô hình diện tích)", "Roots (nghiệm)"], "Al-Khwarizmi và hoàn thành bình phương", "Al-Khwarizmi giải phương trình bậc hai bằng lập luận hình học, đặc biệt là hoàn thành bình phương. Factoring hiện đại là ký hiệu gọn của một ý tưởng hình học lâu đời.", "Tìm kích thước hình chữ nhật, điểm hòa vốn và giao trục của parabol đều cần factoring.", "x^2+5x+6=(x+2)(x+3)", "Factoring giống tháo đồ LEGO: biết mảnh nào ghép lại tạo hình ban đầu.", "Factor: x^2 + 11x + 30.", "(x+5)(x+6)"),
    (49, "Exponential Growth", ["Exponential function (hàm mũ)", "Growth factor (hệ số tăng)", "Compound interest (lãi kép)", "Doubling time (thời gian gấp đôi)", "Decay factor (hệ số giảm)"], "Jacob Bernoulli", "Bernoulli nghiên cứu lãi kép và giới hạn dẫn đến hằng số e. Từ tiền lãi đến vi khuẩn, tăng trưởng mũ cho thấy nhân lặp lại mạnh hơn cộng lặp lại rất nhiều.", "Dân số, viral video, tiền tiết kiệm, phóng xạ và thuốc trong cơ thể có thể dùng exponential models.", "initial x growth_factor^time", "Hàm mũ ban đầu đi nhỏ nhẹ, rồi đột nhiên chạy nước rút.", "500 USD tăng 6% mỗi năm trong 2 năm. Giá trị?", "561.80 USD"),
    (50, "Logarithms Intuition", ["Logarithm (logarit)", "Inverse function (hàm ngược)", "Base (cơ số)", "Exponent question (câu hỏi số mũ)", "Log scale (thang log)"], "John Napier", "Napier giới thiệu logarithms để làm tính toán thiên văn dễ hơn. Trước máy tính, bảng log là công cụ quyền lực giúp biến phép nhân thành phép cộng.", "pH, decibel, động đất, tăng trưởng mũ và khoa học dữ liệu dùng log scale để nén các số rất lớn.", "log_2(32)=5 because 2^5=32", "Logarithm hỏi rất lịch sự: cần số mũ bao nhiêu vậy?", "Giải bằng suy luận: log_5(625).", "4"),
    (51, "Right Triangle Trigonometry", ["Sine (sin)", "Cosine (cos)", "Tangent (tan)", "Opposite side (cạnh đối)", "Adjacent side (cạnh kề)", "Hypotenuse (cạnh huyền)"], "Hipparchus và Al-Battani", "Hipparchus lập bảng dây cung cho thiên văn; các nhà toán học Hồi giáo như Al-Battani phát triển lượng giác mạnh mẽ hơn. Lượng giác sinh ra từ nhu cầu đo trời và đất.", "Đo chiều cao tòa nhà, độ dốc đường, bóng mặt trời và đồ họa 3D đều dùng trig ratios.", "SOH-CAH-TOA", "SOH-CAH-TOA nghe như câu thần chú, nhưng thật ra là ba tỉ số cạnh.", "Tam giác vuông có cạnh đối 8, cạnh kề 15. Tính tan(theta) và cạnh huyền.", "tan=8/15, hypotenuse=17"),
    (52, "Periodicity", ["Periodic function (hàm tuần hoàn)", "Period (chu kỳ)", "Amplitude (biên độ)", "Cycle (chu trình)", "Wave (sóng)"], "Joseph Fourier", "Fourier cho thấy các sóng phức tạp có thể phân tích thành các sóng sine/cosine. Ý tưởng này nằm sau âm thanh số, xử lý ảnh và truyền thông.", "Âm nhạc, thủy triều, nhịp tim, mùa và bánh xe quay đều có periodic behavior.", "f(x+P)=f(x)", "Hàm tuần hoàn là playlist để chế độ repeat.", "Một đèn chớp đều sau mỗi 0.75 giây. Trong 60 giây có bao nhiêu chu kỳ chớp hoàn chỉnh?", "80 chu kỳ"),
    (53, "Finite Differences", ["Finite difference (sai khác hữu hạn)", "First difference (sai khác bậc nhất)", "Second difference (sai khác bậc hai)", "Sequence (dãy số)", "Polynomial degree (bậc đa thức)"], "Isaac Newton và bảng sai khác", "Finite differences được dùng để nội suy bảng số trước thời máy tính. Newton và nhiều nhà toán học dùng sai khác để xấp xỉ hàm và tìm mẫu.", "Khi chỉ có bảng dữ liệu, sai khác giúp đoán mô hình tuyến tính, bậc hai hay phức tạp hơn.", "constant first diff -> linear\nconstant second diff -> quadratic", "Sai khác hữu hạn là toán học hỏi: lần sau khác lần trước bao nhiêu?", "Dãy 4, 9, 16, 25, 36 có first và second differences?", "First: 5,7,9,11; second: 2,2,2"),
    (54, "Inverse Variation and Rational Functions", ["Inverse variation (tỉ lệ nghịch)", "Rational function (hàm phân thức)", "Asymptote (tiệm cận)", "Reciprocal (nghịch đảo)", "Constant product (tích không đổi)"], "Newton và luật nghịch đảo bình phương", "Luật hấp dẫn của Newton có dạng phụ thuộc nghịch đảo bình phương khoảng cách. Ý tưởng 'xa hơn thì yếu hơn theo tỉ lệ' xuất hiện rất nhiều trong vật lý.", "Thời gian hoàn thành công việc, tốc độ-quãng đường, ánh sáng và âm thanh đều có inverse relationships.", "xy=k -> y=k/x", "Tiệm cận là đường mà đồ thị rất thích đến gần nhưng không chịu chạm.", "Nếu y=60/x, x tăng từ 5 lên 10 thì y thay đổi thế nào?", "Từ 12 xuống 6, giảm một nửa"),
    (55, "Optimization", ["Optimization (tối ưu hóa)", "Constraint (ràng buộc)", "Maximum (giá trị lớn nhất)", "Minimum (giá trị nhỏ nhất)", "Objective (mục tiêu)"], "Dido và bài toán đẳng chu", "Truyền thuyết Dido kể về việc dùng một sợi da bò để bao vùng đất lớn nhất. Câu chuyện dẫn đến isoperimetric problem: với chu vi cố định, hình nào có diện tích lớn nhất?", "Thiết kế hộp, ngân sách, lịch tập, đường đi và sản xuất đều là optimization.", "best result under limits", "Tối ưu hóa là khi toán hỏi: làm sao được nhiều nhất mà không phá luật chơi?", "Với chu vi hình chữ nhật 40, nếu cạnh là 8 và 12 thì diện tích? Hình vuông cùng chu vi có diện tích?", "96; hình vuông cạnh 10 có diện tích 100"),
    (56, "Proof and Invariants", ["Proof (chứng minh)", "Invariant (bất biến)", "Counterexample (phản ví dụ)", "Even number (số chẵn)", "Odd number (số lẻ)"], "Emmy Noether", "Noether cho thấy symmetry liên hệ sâu với conservation laws trong vật lý. Ý tưởng bất biến rất mạnh: tìm thứ không đổi, ta hiểu cả hệ thống.", "Chứng minh giúp học sinh không chỉ biết đáp án mà biết vì sao đúng. Bất biến dùng trong game, thuật toán và hình học.", "even + even = even", "Một phản ví dụ nhỏ có thể đánh bại một câu khẳng định rất to.", "Chứng minh tổng của ba số nguyên liên tiếp luôn chia hết cho 3.", "n+(n+1)+(n+2)=3n+3=3(n+1)"),
    (57, "Modeling Project Phone Plans", ["Modeling (mô hình hóa)", "Break-even point (điểm hòa vốn)", "Linear cost (chi phí tuyến tính)", "Parameter (tham số)", "Decision rule (quy tắc quyết định)"], "Katherine Johnson và kiểm tra mô hình", "Katherine Johnson nổi tiếng vì tính toán và kiểm tra quỹ đạo với độ chính xác cao. Modeling không chỉ là lập công thức; còn là kiểm tra kết quả có hợp lý không.", "So sánh gói điện thoại, streaming, gym membership hoặc game subscription là linear modeling trong đời sống.", "Plan A and Plan B intersect at break-even", "Gói rẻ nhất hôm nay có thể không rẻ nhất nếu con dùng nhiều data hơn.", "A=18+5g, B=42+2g. Điểm hòa vốn và chọn gói khi g=12?", "g=8; khi g=12 chọn B"),
    (58, "Modeling Project Projectile Motion", ["Projectile motion (chuyển động ném)", "Height (độ cao)", "Time (thời gian)", "Maximum height (độ cao cực đại)", "Quadratic model (mô hình bậc hai)"], "Galileo", "Galileo dùng thí nghiệm và lập luận để mô tả chuyển động. Projectile motion là câu chuyện đẹp vì nó nối bảng số, parabol, tốc độ và vật lý.", "Bóng rổ, vòi nước, pháo hoa và game physics đều cần mô hình độ cao theo thời gian.", "height rises, slows, peaks, falls", "Bóng không biết đại số, nhưng nó vẫn bay theo parabol.", "Dãy độ cao 0, 14, 24, 30, 32, 30. Đỉnh ở thời điểm nào nếu mỗi bước là 1 giây?", "t=4 giây"),
    (59, "Advanced Mixed Review", ["Synthesis (tổng hợp)", "Strategy (chiến lược)", "Error analysis (phân tích lỗi)", "Justification (biện minh)", "Transfer (chuyển giao kỹ năng)"], "Sophie Germain", "Sophie Germain tự học trong hoàn cảnh rất khó và đóng góp cho số học, đàn hồi học. Câu chuyện của bà nhắc rằng học nâng cao cần kiên trì và tự đặt câu hỏi.", "Bài tổng hợp giống đời thật: không ai nói trước phải dùng công thức nào. Người học phải nhận diện cấu trúc.", "choose the tool before calculating", "Bài tổng hợp giống ngăn kéo dây sạc: phải gỡ đúng đầu trước.", "Một bài có bảng dữ liệu gần tuyến tính và một outlier. Nêu hai cách xử lý hợp lý.", "Giữ và báo cáo ảnh hưởng; hoặc loại nếu có bằng chứng lỗi đo/không thuộc mẫu"),
    (60, "Capstone Mathematical Modeling Presentation", ["Capstone (dự án tổng kết)", "Mathematical communication (giao tiếp toán học)", "Assumption (giả định)", "Limitation (giới hạn)", "Evidence (bằng chứng)"], "Maryam Mirzakhani", "Mirzakhani thường vẽ rất nhiều khi suy nghĩ. Bà là tấm gương cho việc toán học không chỉ là ký hiệu; nó còn là tưởng tượng, hình ảnh, kiên nhẫn và kể câu chuyện logic.", "Một bài trình bày mô hình tốt giúp học sinh luyện cả toán, viết, nói, phản biện và tư duy khoa học.", "question -> model -> compute -> interpret -> critique", "Mô hình không cần hoàn hảo. Nó cần thành thật về điều nó bỏ qua.", "Đề xuất một chủ đề capstone và nêu một biến độc lập, một biến phụ thuộc, một giả định.", "Nhiều đáp án; ví dụ tiết kiệm tiền: tuần là biến độc lập, tiền là biến phụ thuộc, giả định tiết kiệm đều mỗi tuần"),
]


def slugify(text: str) -> str:
    text = text.lower()
    text = re.sub(r"[^a-z0-9]+", "_", text)
    return text.strip("_")


def yaml_string(text: str) -> str:
    return json.dumps(text, ensure_ascii=False)


def clean_core(text: str) -> str:
    text = re.sub(r"\\textbf\{([^{}]+)\}", r"**\1**", text)
    text = re.sub(r"\\emph\{([^{}]+)\}", r"*\1*", text)
    return text.strip()


DOMAIN_NOTES = {
    "number": {
        "bridge": "Number sense (cảm giác về số) là nền của mọi bài nâng cao. Khi em biết số đang nằm ở đâu, lớn nhỏ ra sao, và đơn vị của nó là gì, em ít bị phụ thuộc vào mẹo.",
        "mistake": "Lỗi thường gặp là tính đúng ký hiệu nhưng quên ý nghĩa: số âm có hướng, phân số là phép chia, phần trăm luôn cần biết 'so với cái gì'.",
        "ap": "Trong AP Calculus và AP Statistics sau này, kiểm tra độ lớn, dấu, đơn vị và sai số là thói quen quan trọng trước khi tin vào kết quả.",
    },
    "ratio": {
        "bridge": "Ratios and rates (tỉ số và tốc độ đơn vị) biến các tình huống đời sống thành phép so sánh công bằng. Đây là bước đầu của modeling (mô hình hóa).",
        "mistake": "Lỗi thường gặp là so sánh hai đại lượng khi mẫu số khác nhau, hoặc quên đổi đơn vị trước khi tính.",
        "ap": "Nhiều bài AP dùng rate of change (tốc độ thay đổi), density (mật độ), average value (giá trị trung bình) và units (đơn vị) như một lớp kiểm tra logic.",
    },
    "algebra": {
        "bridge": "Algebra (đại số) là cách viết một câu chuyện bằng ký hiệu. Biến không phải vật bí ẩn; nó là đại diện cho một lượng có thể thay đổi.",
        "mistake": "Lỗi thường gặp là chuyển vế như một thủ thuật mà không giữ ý tưởng balance (cân bằng) giữa hai vế.",
        "ap": "AP yêu cầu học sinh không chỉ giải equation (phương trình) mà còn diễn giải parameter (tham số), assumption (giả định) và solution (nghiệm) trong ngữ cảnh.",
    },
    "linear": {
        "bridge": "Linear thinking (tư duy tuyến tính) nói rằng một lượng thay đổi đều theo lượng khác. Slope (độ dốc) là câu trả lời cho câu hỏi: output thay đổi bao nhiêu khi input tăng 1?",
        "mistake": "Lỗi thường gặp là nhầm slope (độ dốc) với y-intercept (tung độ gốc), hoặc đọc đồ thị mà quên đơn vị trên hai trục.",
        "ap": "Derivative (đạo hàm) trong AP Calculus chính là phiên bản tinh tế hơn của rate of change (tốc độ thay đổi).",
    },
    "geometry": {
        "bridge": "Geometry (hình học) dạy em nhìn cấu trúc: góc, cạnh, khoảng cách, diện tích, thể tích và phép biến hình đều có quy luật.",
        "mistake": "Lỗi thường gặp là dùng công thức trước khi xác định hình nào đang được đo, cạnh nào là cạnh huyền, hoặc tỉ lệ nào tương ứng.",
        "ap": "Vector (vectơ), trigonometry (lượng giác), analytic geometry (hình học giải tích) và optimization (tối ưu hóa) đều dựa vào hình học vững.",
    },
    "data": {
        "bridge": "Statistics and probability (thống kê và xác suất) giúp em suy nghĩ trong điều kiện không chắc chắn. Không phải mọi câu hỏi đều có một số chính xác tuyệt đối.",
        "mistake": "Lỗi thường gặp là kết luận quá mạnh từ mẫu nhỏ, bỏ qua bias (thiên lệch), hoặc nhầm correlation (tương quan) với causation (quan hệ nhân quả).",
        "ap": "AP Statistics, khoa học dữ liệu và machine learning đều bắt đầu từ câu hỏi: dữ liệu được lấy như thế nào và mô hình đáng tin đến đâu?",
    },
    "advanced": {
        "bridge": "Advanced topics (chủ đề nâng cao) nối Grade 7-8 với Algebra 2, Precalculus và AP. Mục tiêu không phải học mẹo nhanh mà là nhận ra dạng mô hình.",
        "mistake": "Lỗi thường gặp là học công thức rời rạc mà không hỏi: quan hệ này tuyến tính, bậc hai, hàm mũ, tuần hoàn hay nghịch đảo?",
        "ap": "AP thích các bài yêu cầu chọn mô hình, giải thích giới hạn của mô hình, và biện minh vì sao phương pháp phù hợp.",
    },
    "project": {
        "bridge": "Mathematical modeling (mô hình hóa toán học) là lúc học sinh dùng công cụ toán để tự trả lời một câu hỏi thật.",
        "mistake": "Lỗi thường gặp là tính rất nhiều nhưng không định nghĩa biến, không ghi đơn vị, hoặc không nêu giả định.",
        "ap": "Free-response style (kiểu trả lời tự luận AP) cần bốn bước: define (định nghĩa), compute (tính), interpret (diễn giải), justify (biện minh).",
    },
}


def domain_for_day(day: int) -> str:
    if day <= 8:
        return "number"
    if day <= 12:
        return "ratio"
    if day <= 20:
        return "algebra"
    if day <= 28:
        return "linear"
    if day <= 38:
        return "geometry"
    if day <= 46:
        return "data"
    if day <= 56:
        return "advanced"
    return "project"


def concept_table(concepts: list[str]) -> str:
    rows = ["| English concept (khái niệm gốc) | Vietnamese meaning (nghĩa tiếng Việt) | How to use it today (dùng trong bài hôm nay) |",
            "|---|---|---|"]
    for concept in concepts:
        if " (" in concept:
            english, vietnamese = concept.split(" (", 1)
            vietnamese = vietnamese.rstrip(")")
        else:
            english, vietnamese = concept, ""
        rows.append(f"| {english} | {vietnamese} | Dùng để đọc đề, đặt câu hỏi, giải thích lời giải và kiểm tra đáp án. |")
    return "\n".join(rows)


def learning_targets(concepts: list[str]) -> str:
    first = concepts[0]
    second = concepts[min(1, len(concepts) - 1)]
    third = concepts[min(2, len(concepts) - 1)]
    return "\n".join([
        f"1. Nhận ra và dùng đúng **{first}** trong một bài toán có ngữ cảnh.",
        f"2. Giải thích bằng lời sự khác nhau hoặc mối liên hệ giữa **{second}** và **{third}**.",
        "3. Trình bày lời giải có đơn vị, có kiểm tra hợp lý, và có ít nhất một câu song ngữ.",
        "4. Làm một bài mở rộng kiểu advanced/AP bridge: không chỉ tính, mà còn giải thích vì sao mô hình phù hợp.",
    ])


def warmup_block(concepts: list[str]) -> str:
    return "\n".join([
        f"1. Viết lại bằng lời của em: **{concepts[0]}** nghĩa là gì?",
        f"2. Tìm trong đời sống một ví dụ có dùng **{concepts[min(1, len(concepts)-1)]}**.",
        "3. Dự đoán: hôm nay khi giải bài, em cần chú ý dấu, đơn vị, hình vẽ, hay giả định?",
        "4. Khoanh một từ tiếng Anh khó đọc nhất trong Key Concepts và đọc to 3 lần.",
    ])


def deep_explanation(item) -> str:
    day, title_en, concepts, role_model, history, application, visual, joke, extra_problem, extra_answer = item
    domain = DOMAIN_NOTES[domain_for_day(day)]
    first = concepts[0]
    second = concepts[min(1, len(concepts) - 1)]
    return f"""Bài hôm nay nên được đọc theo ba lớp.

**Layer 1 - Language (ngôn ngữ).** Trước khi tính, hãy chắc chắn em biết các từ khóa như **{first}** và **{second}** đang chỉ đại lượng nào. Trong sách Mỹ, nhiều câu hỏi không khó vì phép tính, mà khó vì cách đọc đề. Khi thấy một thuật ngữ tiếng Anh, em hãy tự hỏi: "Nó là số, hình, quan hệ, phép biến đổi, hay dữ liệu?"

**Layer 2 - Structure (cấu trúc).** {domain["bridge"]} Cấu trúc là phần không đổi khi số trong đề thay đổi. Nếu em đổi số mà cách giải vẫn giống nhau, em đã tìm thấy cấu trúc.

**Layer 3 - Meaning (ý nghĩa).** {application} Sau khi có đáp án, luôn viết một câu diễn giải: kết quả này nói gì trong tình huống thật? Một đáp án không có đơn vị hoặc không có ý nghĩa giống như một địa chỉ thiếu tên đường.

**Common pitfall (lỗi dễ gặp).** {domain["mistake"]} Cách sửa là dừng 10 giây trước khi tính: ghi đại lượng, đơn vị, và điều kiện áp dụng.

**AP bridge (cầu nối AP).** {domain["ap"]} Với học sinh lớp 7-8, chưa cần làm bài AP thật, nhưng nên tập thói quen: define (định nghĩa biến), compute (tính), interpret (diễn giải), justify (biện minh)."""


def history_expansion(item) -> str:
    day, title_en, concepts, role_model, history, application, visual, joke, extra_problem, extra_answer = item
    return f"""Câu chuyện về **{role_model}** đáng chú ý không chỉ vì có một tên tuổi trong lịch sử, mà vì nó cho thấy toán học được tạo ra bởi nhu cầu thật. Người xưa cần đo đất, chia lương thực, quan sát bầu trời, xây công trình, kiểm tra thương mại, hoặc tìm quy luật trong tự nhiên. Từ đó, một ý tưởng dần trở thành ký hiệu, công thức, rồi bài học trong trường.

Khi đọc lịch sử toán, em không cần nhớ ngày tháng như môn sử. Điều quan trọng là nhớ "vấn đề con người đang cố giải". Với bài **{title_en}**, hãy giữ câu hỏi này trong đầu: nếu không có khái niệm này, người xưa sẽ gặp rắc rối gì khi đo, đếm, xây dựng, mua bán, hoặc dự đoán?

**Reading questions (câu hỏi đọc hiểu).**

1. Nhân vật hoặc nền văn minh hôm nay gặp loại vấn đề thực tế nào?
2. Ý tưởng toán học nào trong Key Concepts giúp giải quyết vấn đề đó?
3. Em thấy điểm nào giống với một tình huống hiện đại: điện thoại, game, thể thao, tiền bạc, bản đồ, khoa học, hay dữ liệu?"""


def application_lab(item) -> str:
    day, title_en, concepts, role_model, history, application, visual, joke, extra_problem, extra_answer = item
    return f"""Chọn một tình huống nhỏ trong đời sống liên quan đến bài hôm nay: tiền tiêu vặt, thời gian chơi game, khoảng cách đi lại, điểm số, thể thao, nấu ăn, hoặc thiết kế phòng học.

1. Đặt một câu hỏi có thể trả lời bằng toán.
2. Ghi ít nhất hai đại lượng và đơn vị.
3. Dùng một thuật ngữ song ngữ, ví dụ **{concepts[0]}**, trong phần giải thích.
4. Tính hoặc lập luận.
5. Viết một câu kết luận bắt đầu bằng: "Điều này có nghĩa là..."

Ví dụ định hướng: {extra_problem}"""


def practice_ladder(item) -> str:
    day, title_en, concepts, role_model, history, application, visual, joke, extra_problem, extra_answer = item
    return f"""**Level A - Fluency (thành thạo cơ bản).**

1. Chép lại công thức, quy tắc, hoặc ý tưởng chính của bài bằng lời của em.
2. Tạo một ví dụ số đơn giản hơn ví dụ chính rồi giải.
3. Giải bài kiểm tra nhanh: {extra_problem}

**Level B - Reasoning (lập luận).**

4. Giải thích vì sao cách làm của em đúng mà không dùng câu "vì công thức nói vậy".
5. Tìm một lỗi mà bạn khác có thể mắc trong bài này, rồi sửa lỗi đó.
6. Đổi ngữ cảnh của bài toán sang thể thao, tiền bạc, bản đồ, khoa học hoặc game.

**Level C - Challenge/AP bridge (thử thách).**

7. Tạo một bài toán mới có cùng cấu trúc nhưng số khác.
8. Viết lời giải theo mẫu AP mini-response: **define - compute - interpret - justify**.
9. Nêu một điều kiện làm cho phương pháp hôm nay không còn áp dụng trực tiếp.

**Quick answer check (kiểm tra nhanh).** Bài Level A số 3: {extra_answer}."""


def reflection_rubric(concepts: list[str]) -> str:
    return f"""| Tiêu chí | 1 điểm | 2 điểm | 3 điểm |
|---|---|---|---|
| Vocabulary (từ vựng) | Nhận ra thuật ngữ | Dùng đúng trong câu | Giải thích được song ngữ |
| Skill (kỹ năng) | Làm theo ví dụ | Tự làm bài tương tự | Kiểm tra được lỗi |
| Reasoning (lập luận) | Có đáp án | Có bước giải rõ | Có diễn giải vì sao đúng |
| Application (ứng dụng) | Nêu ví dụ | Lập bài toán ngắn | Kết nối với đời sống hoặc lịch sử |

Mục tiêu tối thiểu hôm nay: đạt 2 điểm ở hàng **Vocabulary** bằng cách dùng đúng **{concepts[0]}** trong một câu tiếng Việt có kèm thuật ngữ tiếng Anh."""


def load_core_lessons() -> dict[int, tuple[str, str]]:
    source = SOURCE.read_text(encoding="utf-8")
    matches = list(re.finditer(r"\\subsection\{Ngày\s+(\d+):\s+(.+?)\}", source))
    lessons: dict[int, tuple[str, str]] = {}
    for i, match in enumerate(matches):
        day = int(match.group(1))
        vi_title = match.group(2)
        start = match.end()
        end = matches[i + 1].start() if i + 1 < len(matches) else source.find("\\subsection{Gợi ý", start)
        if end == -1:
            end = len(source)
        core = clean_core(source[start:end])
        lessons[day] = (vi_title, core)
    return lessons


def daily_markdown(item, core_title: str, core: str) -> str:
    day, title_en, concepts, role_model, history, application, visual, joke, extra_problem, extra_answer = item
    concept_lines = "\n".join(f"- {c}" for c in concepts)
    file_title = f"Day {day:02d} - {title_en} ({core_title})"
    return f"""---
title: {yaml_string(file_title)}
author: {yaml_string(AUTHOR_DISPLAY)}
date: "2026-06-29"
grade_band: "US Grade 7-8 advanced bridge"
---

# {file_title}

**Time (Thời lượng):** 60-75 minutes  
**Mode (Cách học):** self-study (tự học), guided lesson (bài có người hướng dẫn), or tutoring note (ghi chú gia sư)  
**Author (Tác giả):** {AUTHOR_DISPLAY}

## Learning Targets (Mục tiêu học tập)

{learning_targets(concepts)}

## Key Concepts (Khái niệm trọng tâm song ngữ)

{concept_lines}

## Vocabulary Table (Bảng thuật ngữ song ngữ)

{concept_table(concepts)}

## Warm-up (Khởi động 5 phút)

{warmup_block(concepts)}

## Why It Matters (Vì sao bài này đáng học)

{application}

Hãy đọc các thuật ngữ tiếng Anh trước, rồi nói lại bằng tiếng Việt. Mục tiêu không phải chỉ dịch từ, mà là hiểu ý tưởng: **English term (thuật ngữ tiếng Anh)** là tên dùng trong sách Mỹ, còn phần trong ngoặc là cách em tự giải thích bằng tiếng Việt.

## Deep Explanation (Giải thích nền tảng để đọc hiểu)

{deep_explanation(item)}

## Historical Story (Câu chuyện lịch sử)

**Role model (Tấm gương hôm nay): {role_model}.** {history}

**Math outside the textbook (Toán ngoài sách giáo khoa).** Mỗi ý tưởng toán học trong bài hôm nay từng xuất hiện vì con người cần đo, đếm, dự đoán, xây dựng, giao dịch, chơi trò chơi, quan sát bầu trời hoặc giải thích tự nhiên. Khi học, hãy hỏi: "Ai đã cần ý tưởng này trước mình?"

{history_expansion(item)}

## Quick Visual (Đồ họa nhanh)

```text
{visual}
```

## Tiny Math Joke (Chuyện cười 30 giây)

{joke}

## Core Lesson (Bài học chính)

{core}

## Guided Example Extension (Ví dụ hướng dẫn mở rộng)

**Problem (bài toán).** {extra_problem}

**Plan (kế hoạch).** Đọc đề hai lần. Lần 1 tìm đại lượng và đơn vị. Lần 2 chọn công cụ toán học trong Key Concepts. Nếu bài có hình, vẽ hình trước khi tính. Nếu bài có dữ liệu, tạo bảng nhỏ trước khi kết luận.

**Solution check (kiểm tra).** Kết quả cần khớp với ngữ cảnh: {extra_answer}. Nếu đáp án có đơn vị, hãy viết đơn vị; nếu đáp án là lựa chọn hoặc mô hình, hãy viết điều kiện áp dụng.

## Application Lab (Phòng thí nghiệm ứng dụng)

{application_lab(item)}

## Bilingual Reading Drill (Luyện đọc song ngữ)

1. Đọc to 3 thuật ngữ tiếng Anh trong phần **Key Concepts (Khái niệm trọng tâm)**.
2. Với mỗi thuật ngữ, nói một câu tiếng Việt bắt đầu bằng: "Trong bài này, ... có nghĩa là ..."
3. Viết một câu song ngữ kiểu: "**{concepts[0].split(' (')[0]}** là ... trong tiếng Việt."

## Practice Ladder (Bài tập phân tầng)

{practice_ladder(item)}

## Advanced Thinking (Tư duy nâng cao)

Giải thích bằng lời vì sao phương pháp của em đúng. Nếu có thể, hãy đưa ra hai cách: một cách tính toán và một cách nhìn bằng hình, bảng, hoặc câu chuyện.

**Stretch prompt (câu hỏi mở rộng).** Nếu em phải dạy bài này cho một bạn nhỏ hơn 2 tuổi, em sẽ dùng hình ảnh, câu chuyện, hoặc ví dụ nào để bạn ấy hiểu mà không cần học thuộc?

## Self-Assessment Rubric (Bảng tự đánh giá)

{reflection_rubric(concepts)}

## Answer Check (Kiểm tra đáp án)

Bài kiểm tra nhanh trong Practice Ladder: {extra_answer}.

## Teacher/Parent Prompt (Gợi ý hỏi của giáo viên/phụ huynh)

- "Con đang dùng khái niệm nào: {concepts[0]} hay {concepts[min(1, len(concepts)-1)]}?"
- "Đơn vị hoặc ý nghĩa của đáp án là gì?"
- "Có ví dụ lịch sử hoặc ứng dụng nào làm con nhớ bài này hơn không?"
"""


def index_markdown(items) -> str:
    rows = []
    for item in items:
        day, title_en = item[0], item[1]
        rows.append(f"- [Day {day:02d} - {title_en}](Day_{day:02d}_{slugify(title_en)}.md)")
    return f"""# US Grade 7-8 Advanced Math: 2-Month Bilingual Daily Files

Bộ này gồm 60 file học từng ngày. Mỗi file dùng cấu trúc song ngữ:
**English concept (khái niệm tiếng Việt)**, giải thích chính bằng tiếng Việt,
kèm lịch sử toán học, ứng dụng, chuyện vui, bài tập kỹ năng và tư duy nâng cao.

## Suggested rhythm (Nhịp học gợi ý)

- 5 minutes: đọc Key Concepts (Khái niệm trọng tâm).
- 10 minutes: đọc Historical Story (Câu chuyện lịch sử) và Quick Visual (Đồ họa nhanh).
- 15 minutes: học Core Lesson (Bài học chính).
- 20 minutes: làm bài luyện và Advanced Thinking (Tư duy nâng cao).
- 5 minutes: nói lại bằng lời một thuật ngữ tiếng Anh và một ứng dụng.

## Daily Files

{chr(10).join(rows)}

## Curriculum and History Sources

- Common Core State Standards Initiative: [Mathematics Standards](https://www.thecorestandards.org/Math/)
- College Board: [AP Precalculus Course and Exam Description](https://apcentral.collegeboard.org/media/pdf/ap-precalculus-course-and-exam-description.pdf)
- College Board: [AP Calculus AB and BC Course and Exam Description](https://apcentral.collegeboard.org/media/pdf/ap-calculus-ab-and-bc-course-and-exam-description.pdf)
- National Council of Teachers of Mathematics: [Principles to Actions](https://www.nctm.org/Standards-and-Positions/Principles-to-Actions/)
- University of St Andrews: [MacTutor History of Mathematics](https://mathshistory.st-andrews.ac.uk/)
"""


def teacher_guide() -> str:
    return """# Teacher and Parent Guide (Hướng dẫn cho giáo viên/phụ huynh)

## Mục tiêu

Bộ 60 ngày này không chỉ luyện kỹ năng tính toán. Mục tiêu là giúp học sinh 13 tuổi:

- đọc được thuật ngữ toán bằng tiếng Anh trong chương trình Mỹ;
- giải thích lại bằng tiếng Việt;
- thấy toán học có lịch sử, con người, ứng dụng và câu chuyện;
- rèn nền Algebra 1, Geometry, Algebra 2, Precalculus và AP bridge.

## Cách dạy một ngày

1. Bắt đầu bằng 3 thuật ngữ trong Key Concepts.
2. Hỏi học sinh dự đoán bài học liên quan gì đến đời sống.
3. Đọc câu chuyện lịch sử như một đoạn văn, không biến thành bài thuộc lòng.
4. Làm ví dụ chính, sau đó đổi số để học sinh làm lại.
5. Chọn 2 bài kỹ năng và 1 bài tư duy nâng cao.
6. Kết thúc bằng câu: "Hôm nay con học được ý tưởng nào có thể dùng ngoài lớp học?"

## Cách tăng độ khó

- Yêu cầu học sinh tự viết một bài word problem (bài toán có lời văn).
- Yêu cầu vẽ graph (đồ thị), table (bảng), hoặc diagram (sơ đồ).
- Yêu cầu giải thích bằng đơn vị.
- Yêu cầu so sánh hai phương pháp.
- Với học sinh mạnh, yêu cầu trình bày như AP free-response: define, compute, interpret, justify.

## Cách giảm độ khó

- Cho phép dùng số nhỏ hơn.
- Giữ cùng cấu trúc bài nhưng thay phân số khó bằng số nguyên.
- Cho học sinh nói lời giải trước khi viết.
- Chấm điểm quá trình: đặt biến đúng, chọn công cụ đúng, kiểm tra hợp lý.
"""


def main() -> None:
    lessons = load_core_lessons()
    missing = [item[0] for item in META if item[0] not in lessons]
    if missing:
        raise SystemExit(f"Missing lessons: {missing}")
    OUT.mkdir(parents=True, exist_ok=True)
    for item in META:
        day = item[0]
        vi_title, core = lessons[day]
        filename = OUT / f"Day_{day:02d}_{slugify(item[1])}.md"
        filename.write_text(daily_markdown(item, vi_title, core), encoding="utf-8")
    (OUT / "00_Index.md").write_text(index_markdown(META), encoding="utf-8")
    (OUT / "Teacher_Parent_Guide.md").write_text(teacher_guide(), encoding="utf-8")
    print(f"Wrote {len(META)} daily files plus index and guide to {OUT}")


if __name__ == "__main__":
    main()
