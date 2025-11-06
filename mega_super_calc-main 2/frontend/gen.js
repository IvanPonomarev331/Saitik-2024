

// function getCookie(name) {
// 	var matches = document.cookie.match(new RegExp("(?:^|; )" + name.replace(/([\.$?*|{}\(\)\[\]\\\/\+^])/g, '\\$1') + "=([^;]*)"));
// 	return matches ? decodeURIComponent(matches[1]) : undefined;
// }

// function setCookie(cookieName, cookieValue, expiryDate) {
//     var d = new Date();
//     d.setTime(d.getTime() + (expiryDate*24*60*60*1000));
//     var expires = "expires="+ d.toUTCString();
//     document.cookie = cookieName + "=" + cookieValue + "; " + expires + "; path=/; HttpOnly";
// }

// var token = "123";
// var refresh_token = "123";


function sign_in(){
    var username = $('#login').val();
    var password = $('#password').val();
    $.ajaxSetup({
        contentType: "application/json; charset=utf-8",
        async: false
    });
    $.post('http://127.0.0.1:5000/api/v1/login', JSON.stringify({'username' : username, 'password' : password}), function(obj){
        if (obj['token'] != undefined){
            let token = obj["token"];
            let refresh_token = obj["refresh_token"];
            sessionStorage.setItem('token', token);
            sessionStorage.setItem('refresh_token', refresh_token);
            window.location.replace('index1.html');
        }else{
            $('#Wg').html('Неправильный логин или пароль');
        }
    });
}

function sign_up(){
    var new_username = $('#new_login').val();
    var new_password = $('#new_password').val();
    var new_email = $('#new_email').val();
    $.ajaxSetup({
        contentType: "application/json; charset=utf-8"
    });
    $.post('http://127.0.0.1:5000/api/v1/user', JSON.stringify({"username" : new_username, "password" : new_password, "email" : new_email}), function(obj){
        console.log(obj['message']);
        if (obj['message'] != "Such email/username is already exist"){
            $('#Wg1').html('Регистрация прошла успешно');
        }else{
            $('#Wg1').html('Логин или почта уже используются');
        }
    });
}

function get_token(){
    let token = sessionStorage.getItem('token');
    let refresh_token = sessionStorage.getItem('refresh_token');
    $.ajaxSetup({
        headers:{
           "Authorization": refresh_token
        },
        contentType: "application/json; charset=utf-8"
    });
    $.getJSON('http://127.0.0.1:5000/api/v1/token/refresh', function(obj){
        sessionStorage.setItem('token', obj['token']);
        sessionStorage.setItem('refresh_token', obj['refresh_token']);
    });
}

function gen(type){
    let token = sessionStorage.getItem('token');
    let refresh_token = sessionStorage.getItem('refresh_token');
    console.log(token);
    $.ajaxSetup({
        headers:{
           "Authorization": token
        },
        contentType: "application/json; charset=utf-8",
        async: false
    });
    var task;
    // console.log(qwe);
    $.post('http://127.0.0.1:5000/api/v1/generation', JSON.stringify({"type" : type}), function(obj, err){
        if (err == 401){
            get_token();
            task = gen(type);
            // flag = true;
            console.log(task);
        }else{
            task = obj;
            // flag = true;
            console.log(task);
        }
    });
    // while (flag == false){
    //     // console.log(523);
    // }
    console.log(task);
    // console.log(task["task_id"]);
    return task;
    // return {"task": "gshjdgkhdj", "task_id": 1};
}

function history(){
    let token = sessionStorage.getItem('token');
    let refresh_token = sessionStorage.getItem('refresh_token');
    $.ajaxSetup({
        headers:{
           "Authorization": token
        },
        contentType: "application/json; charset=utf-8",
        async: false
    });
    let hist;
    console.log(72185);
    $.get('http://127.0.0.1:5000/api/v1/history', function(obj, err){
        if (err == 401){
            get_token();
            hist = history();
        }else{
            hist = [];
            console.log(obj);
//            obj = JSON.parse(obj);
            console.log(obj);
            for (let i = 0; obj[i] != undefined; i++) {
                let key = i;
                console.log(obj[key]);
                k = JSON.parse(obj[key]);
                console.log(k);
                let d = [];
                d.push(k["2"]);
                d.push(k["3"]);
                d.push(k["1"]);
                hist.push(d);
            }
        }
    });
    console.log(hist);
    return hist;
}

function send_solve(task_id, type, flag, type_task){
    let token = sessionStorage.getItem('token');
    let refresh_token = sessionStorage.getItem('refresh_token');
    $.ajaxSetup({
        headers:{
           "Authorization": token
        },
        contentType: "application/json; charset=utf-8",
        async: false
    });
    var answer;
    if (flag == 1){
        answer = -1000000000;
        console.log(answer);
    }else{
        answer = $('#ans').val();
    }
    let fl;
    if (type == "tasks")
        fl = true;
    else
        fl = false;
    $.post('http://127.0.0.1:5000/api/v1/solve', JSON.stringify({"task_id" : task_id, "task_flag" : fl, "answer" : answer * 1}), function(obj, err){
        if (err == 401){
            get_token();
            send_solve(task_id, type, flag, type_task);
        }else{
            console.log(obj);
            if (type != "tasks"){
                if (obj["ans"] == 1){
                    rating();
                }else{
                    $('#WA').html(`Неправильный ответ`);
                }
            }else{
                ShowAndGen(type_task);
            }
        }
    });
}

function sign_out(){
    sessionStorage.removeItem("token");
    sessionStorage.removeItem("refresh_token");
    window.location.replace('index.html');
}


function main_page(){
    $('#work_space').html(`
    <div class="row" style="margin-top:20px";>
                    <div class="col-lg-2 col-md-11"></div>
                    <div class="col-lg-3 col-md-11">
                        <div class="card">
                        <img src="unnamed.jpg" class="card-img-top">
                            <div class="card-body">
                                <h5 class="card-title">Лёгкий</h5>
                                <p class="card-text">Примеры, содержащие основные математические операции, такие как сложение, вычитание, умножение и деление</p>
                                <p class="card-text">Задачи позволят отточить навык быстрого счёта</p>
                                <p class="card-text">Время на задачу: 1 минута</p>
                                <a href="https://spacemath.xyz/osnovnie_operacii/" class="btn btn-primary">Почитать</a>
                            </div>
                        </div>
                    </div>
                    <div class="col-lg-3 col-md-11">
                        <div class="card">
                            <img src="GD.png" class="card-img-top">
                            <div class="card-body">
                                <h5 class="card-title">Средний</h5>
                                <p class="card-text">Примеры, содержащие квадратные уравнения различной сложности. Ориентированно на учащихся 8 классов и старше</p>
                                <p class="card-text">Задачи позволяют отточить навык решений квадратных уравнений, встречающихся в программе и старших классов</p>
                                <p class="card-text">Время на задачу: 3 минуты</p>
                                <a href="https://spacemath.xyz/kvadratnoe-uravnenie/" class="btn btn-primary">Почитать</a>
                            </div>
                        </div>
                    </div>
                    <div class="col-lg-3 col-md-11">
                        <div class="card">
                        <img src="Harder.webp" class="card-img-top">
                            <div class="card-body">
                                <h5 class="card-title">Сложный</h5>
                                <p class="card-text">Примеры, содержащие тригонометрические и логарифмические функции. Ориентированно на учащихся старшей школы</p>
                                <p class="card-text">Задачи позволяют отточить навык решений сложных математических примеров, отработать свойства функций и подготовиться к ЕГЭ</p>
                                <p class="card-text">Время на задачу: 5 минут</p>
                                <a href="https://bibl.nngasu.ru/electronicresources/uch-metod/ecology/842968.pdf" class="btn btn-primary">Почитать</a>
                            </div>
                        </div>
                    </div>
                </div>
    `);
}

var t;
var timerInterval = null;
var timerTimeout = null;

function xexe() {
    let num = Math.random() * 100;
    if (num < 1) {
        $('#task').html(`<img src="Troll.jpg" class="img-fluid">`);
    }
}

function list(Time){
    if (t > Time / 3){
        str = '<span class="badge rounded-pill text-bg-success" id = "k"><h3>'+ t +'</h3></span>';
    } else if (t <= Time / 6) {
        str = '<span class="badge rounded-pill text-bg-danger" id = "k"><h3>'+ t +'</h3></span>';
    } else {
        str = '<span class="badge rounded-pill text-bg-warning" id = "k"><h3>'+ t +'</h3></span>';
    }
    $('#k').html(str);
    // console.log(t);
    t--;
    if (t == -1){
        clearInterval(timerInterval);
    }
}

function skip(task_id, type){
    clearInterval(timerInterval);
    clearTimeout(timerTimeout);
    send_solve(task_id, "tasks", 1, type);
    //ShowAndGen(type);
}

function timer(Time, task_id, type) {
    clearInterval(timerInterval);
    clearTimeout(timerTimeout);
    t = Time;
    list(Time);
    timerInterval = setInterval(list, 1000, Time);
    timerTimeout = setTimeout(skip, Time * 1000, task_id, type);
}

function ShowAndGen(type) {
    let task = gen(type);
    str = `<div class="row"><div class="col-2"></div><div class="col-9">
        <div class="input-group mb-3">
        <span class="input-group-text" id="basic-addon1"><h3>` + task["task"] + `</h3></span>
        <input type="text" class="form-control" id="ans">
        </div>
        <button type="button" class="btn btn-secondary" onclick='skip(` + task["task_id"] + `, ` + type + `)'>Пропустить</button>
        <button type="button" class="btn btn-primary" onclick='send_solve(` + task["task_id"] + `, "tasks", 0, ` + type + `)'>Отправить</button>
    </div><div class="col" id="k"></div>
    </div>`;
    $('#type_task').html(str);
    if (type == 1) {
        timer(60, task["task_id"], type);
    } else if(type == 2) {
        timer(180, task["task_id"], type);
    } else {
        timer(300, task["task_id"], type);
    }
}

function show_button(type){
    str = `<button type="button" class="btn btn-primary" onclick='ShowAndGen(` + type + `)'>Начать решать</button>`;
    $('#type_task').html(str);
}

function tasks(){
    str = `<div align='center'> <div class="btn-group btn-group-lg" role="group" aria-label="Группа больших кнопок">
        <input type="radio" class="btn-check" name="btnradio" id="btnradio1" autocomplete="off" checked onclick='show_button(1)'>
        <label class="btn btn-outline-primary" for="btnradio1">Арифметика</label>

        <input type="radio" class="btn-check" name="btnradio" id="btnradio2" autocomplete="off" onclick='show_button(2)'>
        <label class="btn btn-outline-primary" for="btnradio2">Квадратные уравнения</label>

        <input type="radio" class="btn-check" name="btnradio" id="btnradio3" autocomplete="off" onclick='show_button(3)'>
        <label class="btn btn-outline-primary" for="btnradio3">Продвинутый</label>
    </div><div style="margin-top:20px"; id="type_task"><button type="button" class="btn btn-primary" onclick='ShowAndGen(1)'>Начать решать</button></div></div>`;
    $('#work_space').html(str);
}

function show(s, task_id) {
        str = `<div class="input-group mb-3">
        <div id="WA"></div>
        <span class="input-group-text" id="basic-addon1"><h3>` + s + `</h3></span>
        <input type="text" class="form-control" id="ans">
        <button type="button" class="btn btn-primary" onclick='send_solve(` + task_id + `, "rating", 0, -1)'>ОК</button>
        </div>
        <button type="button" class="btn btn-dark" onclick='xexe()'>Испытать удачу</button>`;
    $('#task').html(str);
}

function rating(){
    db = history();
    str = `<div class="row">
    <div class="col-2">
      <div id="list-example" class="list-group">`;
    
    for (let i = 0; i < db.length; ++i) {
        if (db[i][1] == 1) {
            str += `<a class="list-group-item list-group-item-action btn btn-primary --bs-success" href="#list-item-` + (i + 1) + `">Задача ` + (i + 1) +
            `</a><span class="badge text-bg-success">Решено</span>`;
        } else if(db[i][1] == 2) {
            str += `<a class="list-group-item list-group-item-action btn btn-primary" href="#list-item-` + (i + 1) + `">Задача ` + (i + 1) +
            `</a><span class="badge text-bg-warning">Дорешено</span>`;
        } else {
            str += `<a class="list-group-item list-group-item-action btn btn-primary" href="#list-item-` + (i + 1) + `">Задача ` + (i + 1) +
            `</a><span class="badge text-bg-danger">Пропущено</span>`;
        }
    }
    str += `</div></div>
    <div class="col-2">
      <div data-bs-spy="scroll" data-bs-target="#list-example" data-bs-smooth-scroll="true" class="scrollspy-example" tabindex="0">`;
    d = [];
    for (let i = 0; i < db.length; ++i) {
        str += `<h4 id="list-item-`+ (i + 1) + `">` + (i + 1) + `. ` + db[i][0] + `</h4>`;
        if (db[i][1] == 3) {
            str += `<button  class="btn btn-primary" type="button" onclick='show("`+ db[i][0] +`", ` + db[i][2] + `)'>Решить</button>`;
        }
        str += '<p></p>';
    }
    str += `</div></div><div class="col" id="task"></div></div>`;
    $('#work_space').html(str);
}