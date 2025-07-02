var updateBtns = document.getElementsByClassName('update-cart');
//- Lấy tất cả các phần tử HTML có class "update-cart" (thường là các nút "Add to cart") và lưu vào biến updateBtns.


for (let i = 0; i < updateBtns.length; i++) {
    updateBtns[i].addEventListener('click', function() {
//    - Gắn sự kiện click cho mỗi nút. Khi người dùng nhấn nút, hàm bên trong sẽ được gọi.

        var productId = this.dataset.product;
        var action = this.dataset.action;
//        - Lấy giá trị từ các thuộc tính data-product và data-action trong HTML. Ví dụ:

        console.log('productId',productId, 'action',action);
//        - In ra console để kiểm tra ID sản phẩm và hành động (thêm, xóa...).

        console.log('user:',user)
//                console.log('user:', user)
        if(user === 'AnonymousUser'){
            console.log('user not logged')
        } else{
            updateUserOder(productId,action)

        }
//        - Kiểm tra xem người dùng đã đăng nhập chưa. Nếu chưa, chỉ log ra thông báo. Nếu đã đăng nhập, có thể tiếp tục xử lý thêm sản phẩm vào giỏ hàng (ví dụ gọi API).

    });
}


function updateUserOder(productId,action) {
    //  hàm nhận 2 tham số  từ hàm trên         var productId = this.dataset.product;var action = this.dataset.action;  lấy từ  phía html đã đc định nghĩa
    //
    console.log('user logged in , success add')
    var  url= '/update_item/'
    //  link của nút ấn để xl là link của  view
    fetch(url, {
        // dùng để gửi yêu cầu trong js
        method: 'POST',
        //  phương thức gửi ở đây là post
        headers: {
            'Content-Type': 'application/json',
            //  để báo cho server biết đây là kiểu json
            'X-CSRFToken': csrftoken,
        //      khóa bắt buộc trong django
        },
        body: JSON.stringify({'productId':productId,'action':action})
     //     dữ liệu được gửi đi dưới dnagj json sẽ đc bắt ở bên view
     //
     })
        .then((response)=>{
           return  response.json()
        //      chuyển phản hồi từ server thành đối tượng js
        })
        .then((data) =>{
            console.log('data',data)
        //      in dữ liệu phản hồi ra
            location.reload()
        //      reload laij trang web khi ấn vào
        })

}
// note tất cả các nút có class là update-cart ở html đều có tách dụng lên xuông như này và gửi về view update_item xử lý như nhau