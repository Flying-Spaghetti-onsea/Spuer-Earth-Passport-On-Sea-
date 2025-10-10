# pip install qrcode[pil]
from PIL import Image, ImageFont, ImageDraw
import qrcode
import qrcode.image.styledpil
import random
import shutil, os


def gen_idx_embed_img(idx:str):
    fsize=18
    imgsize=48
    font = ImageFont.truetype("simhei",fsize)
    img = Image.new("RGBA",(imgsize,imgsize),(255,255,255))
    draw = ImageDraw.Draw(img)
    draw.text((2,(imgsize-fsize)/2),idx,(255,102,102),font)
    return img


def gen_qr(idx:str):
    idx = "X"+idx
    qr = qrcode.QRCode(
        error_correction=qrcode.constants.ERROR_CORRECT_Q,
        box_size=6,
        border=2,
    )
    data = f"http://aole-tech.cn/skd-basic-authentication?qrcode_license_plate={idx}"
    qr.add_data(data)
    qr.make(fit=True)
    img = qr.make_image(image_factory=qrcode.image.styledpil.StyledPilImage)

    # embed central image
    logo=gen_idx_embed_img(idx)
    pos = (
    (img.size[0] - logo.size[0]) // 2,
    (img.size[1] - logo.size[1]) // 2,
    )
    img.paste(logo, pos)
    # img.save(f"src/qrcode/{idx}.png")
    return img

if __name__=="__main__":
    # gen_idx_embed_img("X0000").save("textpic.png")
    # gen_qr("X0000")
    os.makedirs("src/qrcode",exist_ok=True)
    os.makedirs("src/out",exist_ok=True)
    idx_list = ["{:0>4d}".format(random.randint(500,1800)) for _ in range(10)]
    for id in idx_list:
        qr = gen_qr(id)
        qr.save(f"src/qrcode/{id}.png")
        qr = Image.open(f"src/qrcode/{id}.png").resize((222,222))        # paste to template
        template = Image.open("src/通行证25Xtemplate.png")
        template.paste(qr,(721,251))
        # add idx
        fsize=250
        font = ImageFont.truetype("timesbd.ttf",fsize)
        draw = ImageDraw.Draw(template)
        draw.text((180,220),id,(255,255,255),font)
        template.save(f"src/out/{id}.png")

    shutil.rmtree("src/qrcode")
