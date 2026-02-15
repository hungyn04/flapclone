from sys import argv, exit

debug = reg_fscr = vsync = undying = False
custom_res = (288, 432)
custom_spd = 1
custom_capped_fps = 0

# arg_list = ("-d", "-h", "-f", "-r", "-s", "-l")
inp_arg = argv[1::]
lazy_shit = lambda x: float(inp_arg.pop(ia_index + x))
# return value of the next index and delete it right off
for ia_index, ia_elm in enumerate(inp_arg):
    if ia_elm == "-h":
        print("\nAvailable options:\n")
        print("-h: Display this help")
        print("-d: Enable debug mode")
        print("-f: Enable fullscreen mode")
        print("-r: Use custom game resolution (-r [int a] [int b])")
        print("-s: Use custom game speed (-s [float a]) | Default: 1")
        print("-l: Limit game FPS (-l [float a]) | Default: 0 (Infinite)")
        print("-v: Enable VSync")
        print("-u: Undying")
        exit()
    elif ia_elm == "-d":
        debug = True
    elif ia_elm == "-f":
        reg_fscr = True
    elif ia_elm ==  "-r":
        custom_res = int(lazy_shit(1)), int(lazy_shit(1))
    elif ia_elm ==  "-s":
        custom_spd = lazy_shit(1)
    elif ia_elm ==  "-l":
        custom_capped_fps = lazy_shit(1)
    elif ia_elm ==  "-v":
        vsync = True
    elif ia_elm ==  "-u":
        undying = True
    else:
        print(f'Invalid argument: "{ia_elm}"')
        exit()


def display(fps, ww, wh, other):
    __db = f"FPS: {fps}         \nScreen res: {ww}x{wh}           \nDebug: {other}\n-------------------\nwhat the fuck is going on"
    #                   ^^^^^^^^^                       ^^^^^^^^^
    #               extra spaces so that it will overlap the older text
    print("\033[F" * __db.count("\n") + "\033[?25l" + __db, end="")
