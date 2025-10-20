using Microsoft.EntityFrameworkCore;
using Snapp.DataAccessLayer.Entites;

namespace Snapp.DataAccessLayer.Context
{
    public class DatabaseContext : DbContext
    {
        public DatabaseContext(DbContextOptions<DatabaseContext> options) : base(options)
        {
        }

        protected override void OnModelCreating(ModelBuilder modelBuilder)
        {
            base.OnModelCreating(modelBuilder);
            
            // Configure entity relationships and constraints
            modelBuilder.Entity<User>()
                .HasOne(u => u.Role)
                .WithMany()
                .HasForeignKey(u => u.RoleId)
                .OnDelete(DeleteBehavior.Restrict);
                
            modelBuilder.Entity<User>()
                .HasOne(u => u.UserDetail)
                .WithOne(ud => ud.User)
                .HasForeignKey<UserDetail>(ud => ud.UserId);
                
            modelBuilder.Entity<User>()
                .HasOne(u => u.Driver)
                .WithOne(d => d.User)
                .HasForeignKey<Driver>(d => d.UserId);
        }

        public DbSet<Car> Cars { get; set; }
        public DbSet<Color> Colors { get; set; }
        public DbSet<Driver> Drivers { get; set; }
        public DbSet<Discount> Discounts { get; set; }
        public DbSet<Factor> Factors { get; set; }
        public DbSet<Humidity> Humidities { get; set; }
        public DbSet<MonthType> MonthTypes { get; set; }
        public DbSet<PriceType> PriceTypes { get; set; }
        public DbSet<Role> Roles { get; set; }
        public DbSet<Temperature> Temperatures { get; set; }
        public DbSet<Transact> Transacts { get; set; }
        public DbSet<TransactRate> TransactRates { get; set; }
        public DbSet<User> Users { get; set; }
        public DbSet<UserAddresse> UserAddresses { get; set; }
        public DbSet<UserDetail> UserDetails { get; set; }
        public DbSet<RateType> RateTypes { get; set; }
        public DbSet<Setting> Settings { get; set; }
    }
}
