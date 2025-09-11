import os
from selene import browser, be, have


def test_form(setting_browser, open_browser):

    browser.element('#firstName').type('Алина')
    browser.element('#lastName').type('Истомина')
    browser.element('#userEmail').type('testpost@gmail.com')
    browser.element('label[for="gender-radio-2"]').click()
    browser.element('#userNumber').type('9990001122')
    browser.element('#dateOfBirthInput').click()
    browser.element('.react-datepicker__month-select').click()
    browser.element('option[value="4"]').should(be.visible).click()
    browser.element('.react-datepicker__year-select').click()
    browser.element('option[value="1997"]').should(be.visible).click()
    browser.element('.react-datepicker__day--030').click()
    browser.element('#subjectsInput').type('Computer Science').press_enter()
    browser.element('label[for ="hobbies-checkbox-1"]').click()
    browser.element('#uploadPicture').send_keys(os.path.abspath('file.txt'))
    browser.element('#currentAddress').type('Ленина ул. 1')
    browser.element('#state').click().element('#react-select-3-option-0').click()
    browser.element('#city').click().element('#react-select-4-option-0').click()
    browser.element('#submit').click()

    # проверка формы
    browser.element('#example-modal-sizes-title-lg').should(have.text('Thanks for submitting the form'))
    browser.all('.table-responsive td:nth-child(2)').should(have.texts(
        'Алина Истомина',
        'testpost@gmail.com',
        'Female',
        '9990001122',
        '30 April,1997',
        'Computer Science',
        'Sports',
        'file.txt',
        'Ленина ул. 1',
        'NCR Delhi'
    ))