"""Render-Einstellungen (EEVEE, läuft hier ohne Grafikkarte über Software-OpenGL), Licht- und Welt-Helfer."""
import bpy
from mathutils import Vector

from . import core as C


def setup(res=(1080, 1920), fps=30, samples=24, frame_range=(1, 1), engine="BLENDER_EEVEE", bloom=True, volumetrics=False,
          motion_blur=False):
    sc = bpy.context.scene
    sc.render.engine = engine
    sc.render.resolution_x, sc.render.resolution_y = res
    sc.render.resolution_percentage = 100
    sc.render.fps = fps
    sc.frame_start, sc.frame_end = frame_range
    sc.render.image_settings.file_format = "PNG"
    sc.render.image_settings.color_mode = "RGB"
    sc.render.film_transparent = False
    ee = sc.eevee
    ee.taa_render_samples = samples
    ee.use_gtao = True
    ee.gtao_distance = 0.6
    ee.use_soft_shadows = True
    ee.shadow_cube_size = "1024"
    ee.shadow_cascade_size = "2048"
    ee.use_bloom = bloom
    ee.bloom_intensity = 0.04
    ee.bloom_threshold = 1.0
    ee.use_volumetric_lights = volumetrics
    ee.use_motion_blur = motion_blur
    if volumetrics:
        ee.volumetric_tile_size = "8"
        ee.volumetric_samples = 32
    sc.view_settings.view_transform = "AgX"
    sc.view_settings.look = "AgX - Medium High Contrast"
    sc.view_settings.exposure = 0.0
    return sc


def world(color=(0.02, 0.03, 0.06), strength=1.0, fog_density=0.0, fog_color=(0.5, 0.6, 0.8)):
    w = bpy.data.worlds.get("W") or bpy.data.worlds.new("W")
    bpy.context.scene.world = w
    w.use_nodes = True
    nt = w.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    out = nt.nodes.new("ShaderNodeOutputWorld")
    bg = nt.nodes.new("ShaderNodeBackground")
    bg.inputs["Color"].default_value = (*color, 1)
    bg.inputs["Strength"].default_value = strength
    nt.links.new(bg.outputs[0], out.inputs["Surface"])
    if fog_density:
        vol = nt.nodes.new("ShaderNodeVolumePrincipled")
        vol.inputs["Density"].default_value = fog_density
        vol.inputs["Color"].default_value = (*fog_color, 1)
        vol.inputs["Anisotropy"].default_value = 0.3
        nt.links.new(vol.outputs[0], out.inputs["Volume"])
    return w


def light(name, kind="AREA", loc=(0, 0, 3), target=(0, 0, 1), energy=200, color=(1, 1, 1), size=1.0, spot=None, coll=None):
    ld = bpy.data.lights.new(name, kind)
    ld.energy = energy
    ld.color = color
    if kind == "AREA":
        ld.size = size
    if kind in ("POINT", "SPOT"):
        ld.shadow_soft_size = size
    if kind == "SUN":
        ld.angle = size
    if kind == "SPOT" and spot:
        ld.spot_size, ld.spot_blend = spot
    if hasattr(ld, "use_contact_shadow"):      # nur EEVEE alt
        ld.use_contact_shadow = True
    ob = bpy.data.objects.new(name, ld)
    C.link(ob, coll)
    ob.location = loc
    aim(ob, target)
    return ob


def aim(ob, target):
    d = Vector(target) - Vector(ob.location)
    ob.rotation_mode = "QUATERNION"
    ob.rotation_quaternion = d.to_track_quat("-Z", "Y")


def camera(name="Cam", loc=(0, -4, 1.5), target=(0, 0, 1.2), lens=35, coll=None):
    cd = bpy.data.cameras.new(name)
    cd.lens = lens
    cd.sensor_fit = "VERTICAL"
    cd.sensor_height = 24
    cd.clip_start = 0.05
    cd.clip_end = 400
    ob = bpy.data.objects.new(name, cd)
    C.link(ob, coll)
    ob.location = loc
    aim(ob, target)
    bpy.context.scene.camera = ob
    return ob
