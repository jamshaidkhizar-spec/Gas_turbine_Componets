import streamlit as st

st.set_page_config(page_title="Gas Turbine Components", page_icon="⚙️", layout="centered")

st.title("⚙️ Gas Turbine Components Knowledge Base")

# -----------------------------------------------------------------------------
# Data: Expanded component information with detailed descriptions
# -----------------------------------------------------------------------------
components = {
    "Compressor": {
        "Definition": """The compressor is the first major component of a gas turbine. 
        It draws in atmospheric air and compresses it to a much higher pressure before sending it to the combustion chamber. 
        This high-pressure air is essential for efficient fuel burning and high power output.""",
        "Purpose": """The compressor increases the density of the incoming air, ensuring that when fuel is injected and ignited, 
        the combustion process releases maximum energy. It typically consumes more than half of the turbine’s generated power 
        but is essential for overall efficiency.""",
        "Types": {
            "Axial Flow Compressor": """In an axial compressor, the air flows parallel to the axis of rotation. 
            Multiple rows of rotating and stationary blades progressively compress the air. 
            They are used in large jet engines and industrial turbines due to their high efficiency and ability to handle large volumes of air.""",
            "Centrifugal (Radial) Compressor": """In a centrifugal compressor, air enters near the shaft and is flung outward by centrifugal force. 
            This action increases air pressure. They are mechanically simpler and robust, commonly used in small gas turbines and auxiliary power units."""
        }
    },
    "Combustion Chamber": {
        "Definition": """The combustion chamber (or combustor) is where compressed air from the compressor is mixed with fuel and ignited. 
        It must withstand extremely high temperatures while ensuring complete combustion of fuel.""",
        "Purpose": """Its purpose is to add energy to the compressed air by burning fuel efficiently, producing a high-pressure, high-temperature gas stream 
        that drives the turbine. The design must ensure stable flames, minimal pressure loss, and low emissions.""",
        "Types": {
            "Can Type": """Multiple cylindrical combustion chambers, each with its own fuel injector. 
            Easy to maintain but bulky and less efficient.""",
            "Annular Type": """A single continuous ring-shaped chamber surrounding the shaft. 
            Provides uniform temperature distribution, compact design, and better efficiency.""",
            "Can-Annular Type": """A hybrid combining can combustors arranged around an annular casing. 
            Offers the maintenance ease of can types and the performance of annular designs."""
        }
    },
    "Turbine": {
        "Definition": """The turbine extracts energy from the hot, high-pressure gases exiting the combustion chamber. 
        It consists of rows of stationary vanes and rotating blades that convert thermal energy into mechanical power.""",
        "Purpose": """The turbine’s main job is to drive the compressor and, in power plants or industrial settings, 
        to generate useful shaft power. In jet engines, it powers the compressor and contributes to thrust generation.""",
        "Types": {
            "Single-stage Turbine": """All expansion of gases occurs in one turbine stage. Simple, but less efficient for large engines.""",
            "Multi-stage Turbine": """Gases expand gradually across multiple stages, improving efficiency and extracting more energy.""",
            "Axial Flow Turbine": """Gases flow parallel to the shaft axis. Common in aircraft engines and large industrial turbines.""",
            "Radial Flow Turbine": """Gases flow perpendicular to the shaft axis. More compact, used in small turbines and turbochargers."""
        }
    },
    "Nozzle": {
        "Definition": """The nozzle is the final component in the gas turbine, accelerating the exhaust gases leaving the turbine to high velocity.""",
        "Purpose": """Its purpose is to convert thermal and pressure energy of gases into kinetic energy, producing jet thrust in aircraft engines. 
        In industrial turbines, it helps direct exhaust gases efficiently.""",
        "Types": {
            "Convergent Nozzle": """A narrowing duct that accelerates subsonic gases to near sonic speeds.""",
            "Convergent-Divergent (De Laval) Nozzle": """A nozzle with a throat section. It accelerates gases to supersonic speeds, 
            essential for supersonic aircraft and rockets."""
        }
    },
    "Rotating Blades": {
        "Definition": """Rotating blades are attached to the rotor shaft of compressors and turbines. 
        They interact with the working fluid (air or gas) to either impart energy (compressor) or extract energy (turbine).""",
        "Purpose": """They convert fluid energy into mechanical energy (in turbines) or mechanical energy into fluid energy (in compressors). 
        Blade aerodynamics and materials are critical due to high stresses and temperatures.""",
        "Types": {
            "Compressor Rotor Blades": """Thin, aerodynamic blades that impart kinetic energy to air, compressing it as it passes through stages.""",
            "Turbine Rotor Blades": """Thicker blades designed to withstand hot gases, extracting work to turn the shaft."""
        }
    },
    "Stationary Blades (Stators)": {
        "Definition": """Stationary blades are fixed vanes positioned between rows of rotating blades in compressors and turbines.""",
        "Purpose": """They guide the airflow at the proper angle onto the next row of rotating blades, improving efficiency and preventing flow separation.""",
        "Types": {
            "Compressor Stators": """Guide air progressively through the compressor stages, maintaining optimal pressure rise.""",
            "Turbine Guide Vanes": """Direct hot gases onto turbine blades at the correct angle for maximum energy extraction."""
        }
    },
    "Buckets": {
        "Definition": """Buckets are another name for turbine rotor blades, especially in large industrial gas turbines.""",
        "Purpose": """They extract energy from high-temperature, high-pressure gases and convert it into rotational shaft power.""",
        "Types": {
            "Impulse Buckets": """Gas pressure remains constant, velocity changes. The gas jet strikes the bucket, imparting momentum.""",
            "Reaction Buckets": """Gas pressure drops across the blade, producing both lift and reaction forces for rotation."""
        }
    },
    "Shrouds": {
        "Definition": """Shrouds are metallic covers at blade tips or interlocking blade edges.""",
        "Purpose": """They reduce blade vibration, minimize leakage over blade tips, and improve turbine efficiency.""",
        "Types": {
            "Tip Shrouds": """Seal blade tips to reduce leakage and increase efficiency.""",
            "Interlocking Shrouds": """Blades interlock for structural strength and vibration damping."""
        }
    },
    "Exhaust Frame and Diffusers": {
        "Definition": """The exhaust frame and diffusers are structures at the turbine exit that slow down gases and direct them out efficiently.""",
        "Purpose": """They help recover static pressure, reduce exhaust velocity, and guide gases to the stack or heat recovery unit.""",
        "Types": {
            "Conical Diffuser": """Tapers outwards to slow exhaust gases, recovering pressure.""",
            "Annular Diffuser": """Ring-shaped design, ensures uniform distribution of gases."""
        }
    },
    "Inlet Guide Vanes (IGVs)": {
        "Definition": """Adjustable vanes located at the compressor inlet.""",
        "Purpose": """They regulate airflow into the compressor, prevent stall at low loads, and optimize performance at varying conditions.""",
        "Types": {
            "Fixed IGVs": """Static vanes, cheaper but less adaptable.""",
            "Variable IGVs": """Adjustable vanes that optimize airflow across operating conditions."""
        }
    },
    "Bellmouth": {
        "Definition": """A smooth, rounded duct at the compressor inlet.""",
        "Purpose": """Provides uniform, low-loss airflow into the compressor. Often designed to minimize turbulence and acoustic noise.""",
        "Types": {
            "Standard Bellmouth": """Basic smooth duct for airflow uniformity.""",
            "Acoustic Bellmouth": """Specially lined to reduce inlet noise."""
        }
    },
    "Intake Filters": {
        "Definition": """Filtration system installed at the air intake of a gas turbine.""",
        "Purpose": """Protects the compressor and turbine from dust, debris, salt, and other contaminants that can cause erosion or corrosion.""",
        "Types": {
            "Panel Filters": """Flat panels, first line of defense, easy to replace.""",
            "Cartridge Filters": """Cylindrical filters with high efficiency for fine particles.""",
            "Self-cleaning Filters": """Advanced filters that automatically clean themselves using reverse airflow or shaking mechanisms."""
        }
    }
}

# -----------------------------------------------------------------------------
# UI
# -----------------------------------------------------------------------------
query = st.text_input("Enter Gas Turbine Component (e.g., Compressor, Turbine, IGVs):")

if st.button("Search"):
    match = None
    for comp in components.keys():
        if query.lower() in comp.lower():
            match = comp
            break

    if not match:
        st.error("❌ This is not a recognized gas turbine component.")
    else:
        info = components[match]
        st.subheader(match)
        st.markdown(f"### 📘 Definition\n{info['Definition']}")
        st.markdown(f"### 🎯 Purpose\n{info['Purpose']}")
        st.markdown("### 🛠️ Types")

        for tname, tdesc in info["Types"].items():
            with st.expander(f"{tname}"):
                st.write(tdesc)


