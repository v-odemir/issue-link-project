import java.util.Objects;

public class Home {
    private int id;
    private String name;

    public Home() {
    }

    public Home(int id, String name) {
        this.id = id;
        this.name = name;
    }

    public int getId() {
        return id;
    }

    public void setId(int id) {
        this.id = id;
    }

    public String getName() {
        return name;
    }

    public void setName(String name) {
        this.name = name;
    }

    @Override
    public String toString() {
        return "Home{" +
                "id=" + id +
                ", name='" + name + '\'' +
                '}';
    }

    @Override
    public boolean equals(Object object) {
        if (this == object) {
            return true;
        }
        if (!(object instanceof Home)) {
            return false;
        }
        Home home = (Home) object;
        return id == home.id && Objects.equals(name, home.name);
    }

    @Override
    public int hashCode() {
        return Objects.hash(id, name);
    }
}
