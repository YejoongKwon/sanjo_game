import random
from django.shortcuts import render, redirect

def index(request):
    friends = ['정선영', '권예중', '황나현', '김주은', '최지은']

    # 리셋 요청 처리 (먼저 처리)
    if request.GET.get('reset') == 'true':
        request.session['gift_pairs'] = {}
        request.session.modified = True
        return redirect('/')

    # 세션에 매칭이 없으면 새로 생성
    if 'gift_pairs' not in request.session:
        request.session['gift_pairs'] = {}

    my_receiver = None
    error_message = None
    entered_name = None

    if request.method == 'POST':
        name = request.POST.get('name', '').strip()

        if name not in friends:
            error_message = '올바른 이름을 입력해주세요!'
        else:
            entered_name = name
            # 매칭이 아직 생성되지 않았으면 생성
            if not request.session['gift_pairs']:
                pairs = create_gift_exchange(friends)
                request.session['gift_pairs'] = {giver: receiver for giver, receiver in pairs}
                request.session.modified = True

            # 해당 사람의 매칭 정보만 보여줌
            my_receiver = request.session['gift_pairs'].get(name)

    return render(request, 'gift_exchange/index.html', {
        'friends': friends,
        'my_receiver': my_receiver,
        'error_message': error_message,
        'entered_name': entered_name
    })

def create_gift_exchange(friends):
    """
    각 사람이 다른 사람에게 선물을 주도록 무작위 매칭 생성
    자기 자신에게는 선물을 주지 않도록 보장
    """
    givers = friends.copy()
    receivers = friends.copy()

    # 유효한 매칭을 찾을 때까지 반복
    max_attempts = 100
    for _ in range(max_attempts):
        random.shuffle(receivers)

        # 자기 자신에게 선물을 주는 경우가 있는지 확인
        valid = True
        for i, giver in enumerate(givers):
            if giver == receivers[i]:
                valid = False
                break

        if valid:
            # 유효한 매칭을 찾음
            return list(zip(givers, receivers))

    # 만약 실패하면 원형 배치 사용 (항상 유효)
    random.shuffle(receivers)
    result = []
    for i in range(len(givers)):
        result.append((givers[i], receivers[(i + 1) % len(receivers)]))
    return result
